"""apply_job_controller module"""

import json
import pytz
from datetime import datetime

from utils.status import Status

from controllers.policy_config.policy_config_controller import PolicyConfigController
from controllers.send_email.email_controller import E_MailController
from controllers.tenants.tenant_access_controller import TenantAccessController


class ApplyJobController:
    """This is a class for apply job controller"""

    def __init__(self):
        from app import app, policy_notifications, policy_subject
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.pathfinder_url = app.config['PATHFINDER_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.policy_notifications = policy_notifications
        self.policy_subject = policy_subject
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']
        self.tenant_access_control = app.config['TENANT_ACCESS_CONTROL']
        self.tz = pytz.timezone('Asia/Kolkata')
        self.iwo_url = app.config['IWO_URL']

    def apply_job(self, payload, headers):
        """Returns the apply_job result"""
        candidate_id = payload["candidate_id"]
        job_id = payload["job_id"]
        rank_info = payload.get('rank_info', None)
        query = payload.get('query', None)
        type = payload.get('type', None)
        job_title = payload.get('job_title', '')
        # Email fields
        cc_list = []
        bcc_list = []

        try:
            del payload['rank_info']
        except KeyError:
            pass
        try:
            del payload['query']
        except KeyError:
            pass

        try:
            del payload['type']
        except KeyError:
            pass
        try:
            del payload['job_title']
        except KeyError:
            pass

        header = {"USER-ACCESS-TOKEN": headers['User-Access-Token'], "TENANT-ID": headers['Tenant-Id'], "CLIENT-ID":headers['Client-Id']}
        if self.tenant_access_control[headers['Tenant-Id']].get('project_manager_required', False):
            candidate_policy_payload = self.requests.get \
                ('{}/candidate_metadata/{}?job_id={}'.format(str(self.platform_url),
                                                             candidate_id, job_id), headers=header, allow_redirects=True)
        else:
            candidate_policy_payload = self.requests.get \
                ('{}/candidate_metadata/{}'.format(str(self.platform_url),
                                                   candidate_id), headers=header, allow_redirects=True)
        if candidate_policy_payload.status_code == Status.HTTP_200_OK:
            candidate_policy_payload = candidate_policy_payload.json()

        else:
            return {
                'response': False,
                'message': 'Unable to fetch candidate metadata',
                'status_code': candidate_policy_payload.status_code
            }
        candidate_info = candidate_policy_payload["results"]

        # ---- RM L1 API -----
        if self.tenant_access_control[headers['Tenant-Id']].get('is_rm_email_notification_needed', False) or self.tenant_access_control[headers['Tenant-Id']].get('ismultiple_managers_notification_needed', False):
            job_id = job_id.strip().replace('/','$')
            rm_data = self.requests.get \
                ('{}/job_custom_metadata/{}'.format(str(self.platform_url),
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
            tenants = TenantAccessController()
            rm_info, cc_list, bcc_list = tenants.get_cc_bcc_list(headers['Tenant-Id'], candidate_info, rm_info_list, job_manager_ids)

        if candidate_policy_payload['results']["applying_jobs"] is False:
            if not self.tenant_access_control[headers['Tenant-Id']]['applying_jobs_based_on_bench']:
                return {
                'response': False,
                'message': 'Unable to apply the Job, because Candidate attribute "applying_jobs" is set to False',
                'status_code': 202
                }
            # candidate_info = candidate_policy_payload["results"]
            first_name = candidate_info["first_name"]
            last_name = candidate_info["last_name"]
            candidate_name = (first_name, last_name)
            candidate_name = " ".join(candidate_name)
            candidate_mail = candidate_info["email"]
            line_manager_email = candidate_info.get("line_manager_email", " ")
            line_manager_name = f'{candidate_info.get("manager_first_name", "")} {candidate_info.get("manager_last_name", "")}'
            tenant_id = headers['Tenant-Id']

            cand_info = {"candidate_name": str(candidate_name),
                    "line_manager_name": str(line_manager_name),
                    "candidate_id": str(candidate_id),
                    "job_title": str(job_title),
                    "job_id": str(job_id),
                    "approval_link":
                    "{}/approval_request/{}/{}/{}".format(self.tenant_access_control[tenant_id]['pathfinder_url'],
                                                        tenant_id,
                                                        candidate_id,
                                                        job_id.strip().replace('/','$').replace(' ', '#'))}

            if self.tenant_access_control[headers['Tenant-Id']].get('ismultiple_managers_notification_needed', False):
                cand_info.update({"job_id": str(job_id).strip().replace('$','/')})
                cand_info.update({"apply_on": datetime.now(self.tz).strftime('%Y-%m-%d, %H:%M:%S')})
                body = self.policy_notifications["policy15"].format(**cand_info)
                subject = self.policy_subject["policy15"].format(**cand_info)

            elif self.tenant_access_control[headers['Tenant-Id']].get('project_manager_required', False):
                body = self.policy_notifications["policy14"].format(**cand_info)
                subject = self.policy_subject["policy14"].format(**cand_info)
            else:
                body = self.policy_notifications["policy1"].format(**cand_info)
                subject = self.policy_subject["policy1"].format(**cand_info)

            mail_payload = {
                "from_email": "",
                "from_name": candidate_name,
                "subject": subject,
                "body": body,
                "recipients": line_manager_email,
                "cc":cc_list,
                "bcc":bcc_list
            }
            send_email_notification = E_MailController()
            mail_response = send_email_notification.send_mail(mail_payload)

            if self.tenant_access_control[headers['Tenant-Id']].get('project_manager_required', False):
                fully_bench = candidate_info.get('fully_bench', False)
                virtual_bench = candidate_info.get('virtual_bench')
                if fully_bench or virtual_bench:
                    result = self.requests.post \
                        ('{}/applications'.format(str(self.platform_url)), data=json.dumps(payload),
                         headers={**self.headers, **headers}, allow_redirects=True)
                    if result.status_code == Status.HTTP_201_CREATED:
                        return_result = result.json()
                        if return_result['response'] == 'success':
                            lm_approval_payload = {
                                "candidate_id": candidate_id,
                                "job_id": job_id.strip().replace('/', '$').replace(' ', '#'),
                                "application_status": 'approved',
                                "release_date": None,
                                "rejection_reason": None,
                                "additional_comment": None,
                                "rejected": False,
                                "rejected_date": None,
                                "lm_check": False,
                                "rm_check": False
                            }
                            result = self.requests.post \
                                ('{}/line_manager_approval'.format(str(self.platform_url)), data=json.dumps(lm_approval_payload),
                                 headers={**self.headers, **headers}, allow_redirects=True)
                            if result.status_code == Status.HTTP_201_CREATED:
                                return_result = result.json()
                                if return_result['response'] == 'success':
                                    return {'response': True, 'status': "applied"}
                    elif result.status_code == Status.HTTP_400_BAD_REQUEST:
                        response = result.json()
                        return {'response': False, 'message': response['message'], 'status_code': result.status_code}
                    elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
                        return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
                    else:
                        response = result.json()
                        return {'response': False, 'message': response['message'], 'status_code': result.status_code}
                else:
                    for proj_manager_data in candidate_info.get('project_manager_details', []):
                        name = f'{proj_manager_data.get("first_name", "")} {proj_manager_data.get("last_name", "")}'
                        body = self.policy_notifications["policy1"].format(
                            line_manager_name = str(name),
                            job_title = str(job_title),
                            job_id = str(job_id),
                            candidate_name = str(candidate_name),
                            candidate_id = str(candidate_id),
                            approval_link = ("{}/approval_request/{}/{}/{}".format(
                                self.tenant_access_control[tenant_id]['pathfinder_url'],
                                tenant_id,
                                candidate_id,
                                job_id.strip().replace('/', '$').replace(' ', '#'),
                                True
                            ))
                        )
                        subject = self.policy_subject["policy1"].format(
                            candidate_name = str(candidate_name),
                            candidate_id = str(candidate_id)
                        )
                        mail_payload = {
                            "from_email": "",
                            "from_name": candidate_name,
                            "subject": subject,
                            "body": body,
                            "recipients": proj_manager_data.get("email", " ")
                        }
                        send_email_notification = E_MailController()
                        mail_response = send_email_notification.send_mail(mail_payload)

            if 'release_date' not in payload.keys():
                payload['release_date']= None
            if 'rejected_date' not in payload.keys():
                payload['rejected_date'] = None
            if 'rejected' not in payload.keys():
                payload['rejected'] = None
                payload['rejection_reason'] = None
                payload['additional_comment'] = None

            payload['application_status'] = "approval_pending"
            payload['lm_check'] = False
            payload['rm_check'] = False

            # PF-3162 for multiple project manager approval
            proj_manager_count = len(candidate_info.get('project_manager_details', []))
            if proj_manager_count:
                payload['proj_manager_count'] = str(proj_manager_count)

            result = self.requests.post \
                ('{}/line_manager_approval'.format(str(self.platform_url)), data=json.dumps(payload),
                 headers={**self.headers, **headers}, allow_redirects=True)
            if result.status_code == Status.HTTP_201_CREATED:
                return_result = result.json()
                if return_result['response'] == 'success':
                    return {'response': True,"status":"approval_pending"}
            elif result.status_code == Status.HTTP_400_BAD_REQUEST:
                response = result.json()
                return {'response': False, 'message': response['message'], 'status_code': result.status_code}
            elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
                return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
            else:
                response = result.json()
                return {'response': False, 'message': response['message'], 'status_code': result.status_code}
        else:
            result = self.requests.post \
                ('{}/applications'.format(str(self.platform_url)), data=json.dumps(payload),
                 headers={**self.headers, **headers}, allow_redirects=True)
            if result.status_code == Status.HTTP_201_CREATED:
                return_result = result.json()
                if return_result['response'] == 'success':
                    if self.tenant_access_control[headers['Tenant-Id']].get('ismultiple_managers_notification_needed', False):
                        self.email_notification_trigger(headers, candidate_info, rm_info, job_title, job_id, candidate_id, "policy13","rm", cc_list, bcc_list)

                    if self.tenant_access_control[headers['Tenant-Id']].get('is_rm_email_notification_needed', False):
                        self.email_notification_trigger(headers, candidate_info, rm_info_list[0], job_title, job_id,
                                                        candidate_id, "policy11",
                                                        "lm")
                        for rm_info in rm_info_list:
                            self.email_notification_trigger(headers, candidate_info, rm_info, job_title, job_id,
                                                            candidate_id, "policy11", "rm")

                    if 'rejected_date' not in payload.keys():
                        payload['rejected_date'] = None
                    payload['application_status'] = "approved"
                    payload['rejected'] = False
                    payload['release_date'] = None
                    payload['rejection_reason'] = None
                    payload['additional_comment'] = None
                    payload['lm_check'] = False
                    payload['rm_check'] = False
                    result = self.requests.post \
                        ('{}/line_manager_approval'.format(str(self.platform_url)), data=json.dumps(payload),
                         headers={**self.headers, **headers}, allow_redirects=True)
                    if result.status_code == Status.HTTP_201_CREATED:
                        return_result = result.json()
                        if return_result['response'] == 'success':
                            logging_payload = {
                                'client_id': self.client_id,
                                'app_id': self.app_id,
                                'product_id': self.product_id,
                                'log_type': 'api_transaction',
                                'storage': 'ds',
                                'data': {
                                    'candidate_id': payload['candidate_id'],
                                    'endpoint': 'apply_job',
                                    'job_id': payload['job_id'],
                                    'rank_info': rank_info,
                                    'query': query,
                                    'type': type,
                                    'event': 'Jobs: Apply jobs'
                                }
                            }
                            self.logger.log_metrics(logging_payload)
                            return {'response': True,"status":"applied"}

            elif result.status_code == Status.HTTP_400_BAD_REQUEST:
                response = result.json()
                return {'response': False, 'message': response['message'], 'status_code': result.status_code}
            elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
                return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
            else:
                response = result.json()
                return {'response': False, 'message': response['message'], 'status_code': result.status_code}

    def withdraw_job(self, payload, headers):
        try:
            payload.pop('job_title')
        except KeyError:
            pass
        result = self.requests.put(
            '{}/applications'.format(str(self.platform_url)),
            data=json.dumps(payload),
            headers={**self.headers, **headers}, allow_redirects=True
        )
        if result.status_code == Status.HTTP_201_CREATED:
            return_result = result.json()
            if return_result['response'] == 'success':
                return {'response': True}
        return_result = result.json()
        return {'response': False, 'message': return_result['message'], 'status_code': result.status_code}

    def email_notification_trigger(self, headers, candidate_info, rm_info, job_title, job_id, candidate_id, policy, type, cc_list=[], bcc_list=[]):
        # Email notification ----
        tenant_id = headers['Tenant-Id']
        if rm_info.get("email") or candidate_info.get("email"):
            first_name = candidate_info.get("first_name")
            last_name = candidate_info.get("last_name")
            candidate_name = (first_name, last_name)
            candidate_name = " ".join(candidate_name)
            candidate_mail = candidate_info.get("email")
            line_manager_email = candidate_info.get("line_manager_email", " ")
            line_manager_name = f'{candidate_info.get("manager_first_name", "")} {candidate_info.get("manager_last_name", "")}'
            resource_manager_email = rm_info.get("email", " ")
            resource_manager_name = f'{rm_info.get("first_name", "")} {rm_info.get("last_name", "")}'
            #manager_ids = rm_info.resource_manager_id
            # for resource_manager in manager_ids:
            if type == "rm":
                applied_on = rm_info.get("applied_on")
            else:
                applied_on = candidate_info.get("applied_on")
            content = {"manager": resource_manager_name,
                       "candidate_name": candidate_name,
                       "job_title": job_title,
                       "apply_on": applied_on
                       }
            if policy == "policy11":
                content.update({"jscore_link": str(self.iwo_url)})
                body = self.policy_notifications[policy].format(**content)
            if policy == "policy13":
                content.update({"job_id": str(job_id).strip().replace('$','/')})
                content.update({"apply_on": datetime.now(self.tz).strftime('%Y-%m-%d, %H:%M:%S')})
                content.update({"candidate_id": candidate_id})
                iwo_url = self.tenant_access_control[tenant_id]['iwo_url'] + '/'+str(job_id).strip().replace('$','/')
                content.update({"pro_rej_link": iwo_url})
                body = self.policy_notifications[policy].format(**content)
            else:
                body = self.policy_notifications[policy].format(
                    str(line_manager_name),
                    str(job_title),
                    str(job_id),
                    str(candidate_name),
                    str(candidate_id),
                    ("{}/approval_request/{}/{}/{}".format(
                        self.tenant_access_control[tenant_id]['pathfinder_url'],
                        tenant_id,
                        candidate_id,
                        job_id.replace('/', '$'),
                        True
                    ))
                )
            subject = self.policy_subject[policy].format(**content)
            if type == "rm":
                manager_email = resource_manager_email
            else:
                manager_email = line_manager_email
            mail_payload = {
                "from_email": "",
                "from_name": candidate_name,
                "subject": subject,
                "body": body,
                "recipients": manager_email,
                "cc": cc_list,
                "bcc": bcc_list
            }
            if manager_email is not None or manager_email != "":
                send_email_notification = E_MailController()
                mail_response = send_email_notification.send_mail(mail_payload)

        # email notification logic end ---
