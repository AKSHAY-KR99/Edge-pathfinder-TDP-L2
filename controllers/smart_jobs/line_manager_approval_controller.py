"""line_manager_approval_controller module"""

from utils.status import Status
from datetime import datetime
from controllers.send_email.email_controller import E_MailController
import json
import pandas as pd
import pytz
from datetime import datetime
from utils.logging_service import EventLoggingService
from controllers.tenants.tenant_access_controller import TenantAccessController
from controllers.policy_config.policy_config_controller import PolicyConfigController


class LineMangerApprovalController:
    """This is a class for line_manager_approval controller ."""

    def __init__(self):
        from app import app, line_manager_mail_info, policy_notifications, policy_subject
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.pathfinder_url = app.config['PATHFINDER_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.tenant_access_control = app.config['TENANT_ACCESS_CONTROL']
        self.line_manager_mail_info = line_manager_mail_info
        self.policy_notifications = policy_notifications
        self.policy_subject = policy_subject
        self.tz = pytz.timezone('Asia/Kolkata')
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def check_release_date_cut_off(self, release_date, N=2):
        future_date = datetime.today() + pd.DateOffset(months=N)
        future_date_str = future_date.strftime("%Y-%m-%d")

        return True if release_date <= future_date_str else False

    def line_manager_approval(self, payload, headers):
        header = {"USER-ACCESS-TOKEN": headers['User-Access-Token'], "TENANT-ID": headers['Tenant-Id'], "CLIENT-ID":headers['Client-Id']}
        if self.tenant_access_control[headers['Tenant-Id']].get('project_manager_required', False):
            candidate_api_response = self.requests.get \
                ('{}/candidate_metadata/{}?job_id={}'.format(str(self.platform_url),
                                                   payload['candidate_id'],payload['job_id']), headers=header, allow_redirects=True)
        else:
            candidate_api_response = self.requests.get \
                ('{}/candidate_metadata/{}'.format(str(self.platform_url),
                                               payload['candidate_id']), headers=header, allow_redirects=True)
        # ----RM L1 API-----------
        # Email extra fields
        cc_list = []
        bcc_list = []
        rm_info = {}
        job_id = payload.get('job_id', '')
        if self.tenant_access_control[headers['Tenant-Id']].get('ismultiple_managers_notification_needed', False):
            job_id = job_id.strip().replace('/','$')
            rm_data = self.requests.get('{}/job_custom_metadata/{}'.format(str(self.platform_url),
                                                    job_id), headers=header, allow_redirects=True)

            if rm_data.status_code == Status.HTTP_200_OK:
                rm_result_data = rm_data.json()
            else:
                return {
                    'response': False,
                    'message': 'Unable to fetch job custom metadata',
                    'status_code': rm_data.status_code
                }
            rm_info_list = rm_result_data["results"]
            job_manager_ids = rm_result_data["job_managers_ids"]
            candidate_info = candidate_api_response.json()["results"]
            tenants = TenantAccessController()
            rm_info, cc_list, bcc_list = tenants.get_cc_bcc_list(headers['Tenant-Id'], candidate_info, rm_info_list, job_manager_ids)

        job_title = payload.get('job_title', '')
        applied_on = payload.get('applied_on', '')
        try:
            payload.pop('job_title')
        except KeyError:
            pass
        try:
            payload.pop('applied_on')
        except KeyError:
            pass
        logging_payload = {
            'client_id': headers.get("Tenant-Id"),
            'app_id': self.app_id,
            'product_id': self.product_id,
            'log_type': 'api_transaction',
            'data': {
                'event': 'application_processing',
                'endpoint': 'application_processing_info',
                'manager_id':  headers.get('Client-Id')
            }
            }
        if candidate_api_response.status_code == Status.HTTP_200_OK:
            candidate_info = candidate_api_response.json()
            candidate_info = candidate_info["results"]
            first_name = candidate_info["first_name"]
            last_name = candidate_info["last_name"]
            candidate_name = (first_name, last_name)
            candidate_name = " ".join(candidate_name)
            candidate_mail = candidate_info["email"]
            line_manager_email = candidate_info["line_manager_email"]
            manager_first_name = candidate_info["manager_first_name"]
            manager_last_name = candidate_info["manager_last_name"] if candidate_info["manager_last_name"] else  ''
            line_manager_name = ''

            if self.tenant_access_control[headers['Tenant-Id']].get('project_manager_required', False):
                project_manager_id = headers['Client-Id']
                project_manager_details = candidate_info.get("project_manager_details", [])
                for pmd in project_manager_details:
                    if pmd['id'] == project_manager_id:
                        line_manager_name = " ".join((pmd['first_name'], pmd['last_name']))
                        break
            else:
                line_manager_name = " ".join((manager_first_name, manager_last_name))

            send_email_notification = E_MailController()

            response_result = {}
            if payload["line_manager_response"]:
                body = self.line_manager_mail_info["approval_mail_body"].format(
                    str(candidate_name), str(job_title),
                    str(payload['job_id']), str(applied_on), str(line_manager_name)
                )
                subject = self.line_manager_mail_info["approval_subject"]
                mail_payload = {
                    "from_email": "",
                    "from_name": candidate_name,
                    "subject": subject,
                    "body": body,
                    "recipients": candidate_mail,
                    "cc":cc_list,
                    "bcc":bcc_list
                }
                if self.tenant_access_control[headers['Tenant-Id']].get('ismultiple_managers_notification_needed', False):
                    content = {"manager": f'{rm_info.get("first_name", "")} {rm_info.get("last_name", "")}',
                            "candidate_name": candidate_name,
                            "job_title": job_title,
                            "job_id": str(job_id).strip().replace('$','/'),
                            "apply_on": datetime.now(self.tz).strftime('%Y-%m-%d, %H:%M:%S'),
                            "candidate_id": payload['candidate_id'],
                            "pro_rej_link": self.tenant_access_control[headers['Tenant-Id']]['iwo_url'] + '/'+ str(job_id).strip().replace('$','/')
                            }
                    body = self.policy_notifications["policy13"].format(**content)
                    subject =self.policy_subject["policy13"].format(**content)
                    mail_payload.update({"subject": subject, "body": body, "recipients": rm_info.get("email", " ")})
                mail_response = send_email_notification.send_mail(mail_payload)
                mail_success = mail_response["response"]
                response_result["approval"] = True

                if 'rejected_date' not in payload.keys():
                    payload['rejected_date'] = None
                    payload['rejection_reason'] = None
                    payload['additional_comment'] = None
                payload['application_status'] = "approved"
                payload['rejected'] = False

                apply_job_payload = {"candidate_id": payload['candidate_id'], "job_id": payload['job_id']}

                result = self.requests.post \
                    ('{}/applications'.format(str(self.platform_url)), data=json.dumps(apply_job_payload),
                     headers={**self.headers, **headers}, allow_redirects=True)

                if result.status_code == Status.HTTP_201_CREATED:
                    return_result = result.json()
                    if return_result['response'] == 'success':
                        del payload['line_manager_response']
                        payload['release_date'] = str(payload['release_date'])
                        payload['lm_check'] = True
                        payload['rm_check'] = False

                        logging_payload['data'].update(payload) # creating the logging payload
                        payload.pop('line_manager_role',None) # line_manger_role was added only for event logging purpose

                        # resource manager check applicable only if email is sent to RM
                        if self.tenant_access_control[headers['Tenant-Id']].get('is_rm_email_notification_needed', False):
                            payload['rm_check'] = True
                        result = self.requests.post \
                            ('{}/line_manager_approval'.format(str(self.platform_url)), data=json.dumps(payload),
                             headers={**self.headers, **headers}, allow_redirects=True)
                        if result.status_code == Status.HTTP_201_CREATED:
                            return_result = result.json()
                            if return_result['response'] == 'success':
                                response_result['response'] = True
                                response_result['status_code'] = result.status_code
                                # Event logging on successful  approval
                                EventLoggingService().push_data(logging_payload)
                                return response_result
                        else:
                            return_result = result.json()
                            response_result['response'] = False
                            response_result['status_code'] = result.status_code
                            response_result['message'] = return_result.get('message', None)
                            return response_result

                    else:
                        return_result = result.json()
                        response_result['response'] = False
                        response_result['status_code'] = result.status_code
                        response_result['message'] = return_result.get('message', None)
                        return response_result


                else:
                    return_result = result.json()
                    response_result['response'] = False
                    response_result['status_code'] = result.status_code
                    response_result['message'] = return_result.get('message', None)
                    return response_result

            else:
                body = self.line_manager_mail_info["rejection_mail_body"].format(
                    str(candidate_name), str(job_title),
                    str(payload['job_id']), str(applied_on), str(line_manager_name)
                )
                subject = self.line_manager_mail_info["rejection_subject"]
                mail_payload = {
                    "from_email": "",
                    "from_name": candidate_name,
                    "subject": subject,
                    "body": body,
                    "recipients": candidate_mail
                }

                mail_response = send_email_notification.send_mail(mail_payload)
                response_result["approval"] = False
                payload['release_date'] = None
                payload['application_status'] = "rejected"
                payload['rejected'] = True
                payload['rejection_reason'] = payload['rejection_reason']
                payload['rejected_date'] = datetime.now(self.tz).date().strftime('%Y-%m-%d')
                del payload['line_manager_response']
                payload['lm_check'] = True
                payload['rm_check'] = False
                # resource manager check applicable only if email is sent to RM
                if self.tenant_access_control[headers['Tenant-Id']].get('is_rm_email_notification_needed', False):
                    payload['rm_check'] = True

                logging_payload['data'].update(payload) # creating the logging payload
                payload.pop('line_manager_role', None)  # line_manger_role was added only for event logging purpose

                result = self.requests.post \
                    ('{}/line_manager_approval'.format(str(self.platform_url)), data=json.dumps(payload),
                     headers={**self.headers, **headers}, allow_redirects=True)

                if result.status_code == Status.HTTP_201_CREATED:
                    return_result = result.json()
                    if return_result['response'] == 'success':
                        response_result['response'] = True
                        response_result['status_code'] = result.status_code
                        # Event logging on approval rejection
                        EventLoggingService().push_data(logging_payload)
                        return response_result
                else:
                    return_result = result.json()
                    response_result['response'] = False
                    response_result['status_code'] = result.status_code
                    response_result['message'] = return_result.get('message', None)
                    return response_result

        elif candidate_api_response.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {
                'response': False,
                'message': 'Session has expired',
                'status_code': candidate_api_response.status_code
            }
        else:
            return {
                'response': False,
                'message': 'Unable to fetch candidate metadata',
                'status_code': candidate_api_response.status_code
            }

    def line_manager_approval_temp(self, payload, headers):
        header = {"TENANT-ID": headers['Tenant-Id']}
        candidate_api_response = self.requests.get \
            ('{}/candidate_metadata/{}?job_id={}'.format(str(self.platform_url),
                                                         payload['candidate_id'], payload['job_id']), headers=header,
             allow_redirects=True)

        if candidate_api_response.status_code == Status.HTTP_200_OK:
            response_result = {}
            if payload["line_manager_response"]:
                response_result["approval"] = True
                payload['rejected_date'] = None
                payload['rejection_reason'] = None
                payload['additional_comment'] = None
                payload['application_status'] = "approved"
                payload['rejected'] = False

                apply_job_payload = {"candidate_id": payload['candidate_id'], "job_id": payload['job_id']}

                result = self.requests.post \
                    ('{}/applications_temp'.format(str(self.platform_url)), data=json.dumps(apply_job_payload),
                     headers={**self.headers, **headers}, allow_redirects=True)

                if result.status_code == Status.HTTP_201_CREATED and result.json()['response'] == 'success':
                    del payload['line_manager_response']
                    payload['release_date'] = str(payload['release_date'])
            else:
                response_result["approval"] = False
                payload['release_date'] = None
                payload['application_status'] = "rejected"
                payload['rejected'] = True
                payload['additional_comment'] = "Rejected due to expired/cancelled RRs"
                payload['rejection_reason'] = "expired/cancelled"
                payload['rejected_date'] = datetime.now(self.tz).date().strftime('%Y-%m-%d')
                del payload['line_manager_response']

            payload['lm_check'] = True
            payload['rm_check'] = False
            result = self.requests.post \
                ('{}/line_manager_approval_temp'.format(str(self.platform_url)), data=json.dumps(payload),
                 headers={**self.headers, **headers}, allow_redirects=True)
            if result.status_code == Status.HTTP_201_CREATED and result.json()['response'] == 'success':
                response_result['response'] = True
            else:
                return_result = result.json()
                response_result['response'] = False
                response_result['message'] = return_result.get('message', None)
            response_result['status_code'] = result.status_code
            return response_result



