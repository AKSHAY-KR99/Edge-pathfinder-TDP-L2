"""express_interest_controller module"""

import json
import datetime

from utils.status import Status
from controllers.send_email.email_controller import E_MailController


class ExpressInterestController:
    """ Candidate can express his interest for card jobs """

    def __init__(self):
        from app import app, policy_notifications, policy_subject
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']
        self.policy_notifications = policy_notifications
        self.policy_subject = policy_subject
        self.iwo_url = app.config['IWO_URL']
        self.tenant_access_control = app.config['TENANT_ACCESS_CONTROL']


    def express_interest_on_job(self, payload, headers):
        """method for express interest on job"""
        candidate_id = payload["candidate_id"]
        job_id = payload["job_id"]
        rank_info = payload.get('rank_info', None)
        query = payload.get('query', None)
        type = payload.get('type', None)
        job_title = payload.get('job_title', '')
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

        result = self.requests.post\
            ('{}/express_interest'.format(str(self.platform_url)), data=json.dumps(payload),
                         headers={**self.headers, **headers}, allow_redirects=True)

        if result.status_code == Status.HTTP_201_CREATED:
            return_result = result.json()

            # Email notification ----
            if self.tenant_access_control[headers.get('Tenant-Id')].get('is_hm_email_notification_needed', False):
                hm_info = return_result["result"]["results"]
                if hm_info.get("hm_email"):
                    first_name = hm_info.get("first_name")
                    last_name = hm_info.get("last_name")
                    applied_on = datetime.datetime.today().strftime("%Y-%m-%d")
                    candidate_name = (first_name, last_name)
                    candidate_name = " ".join(candidate_name)
                    candidate_mail = hm_info.get("candidate_email")
                    jobs_title = hm_info.get("title")
                    hiring_manager_email = hm_info.get("hm_email", " ")
                    hiring_manager_name = f'{hm_info.get("hm_first_name", "")} {hm_info.get("hm_last_name", "")}'
                    jscore_url = str(self.iwo_url)
                    content = {"manager": hiring_manager_name,
                               "candidate_name": candidate_name,
                               "candidate_id": candidate_id,
                               "job_id": job_id,
                               "job_title": jobs_title,
                               "apply_on": applied_on,
                               "jscore_link": jscore_url
                               }
                    body = self.policy_notifications["policy12"].format(**content)
                    subject = self.policy_subject["policy12"].format(str(candidate_name))
                    mail_payload = {
                        "from_email": "",
                        "from_name": candidate_name,
                        "subject": subject,
                        "body": body,
                        "recipients": hiring_manager_email
                    }
                    send_email_notification = E_MailController()
                    mail_response = send_email_notification.send_mail(mail_payload)

            # email notification logic end ---

            if return_result['response'] == 'success':
                logging_payload = {
                    'client_id': self.client_id,
                    'app_id': self.app_id,
                    'product_id': self.product_id,
                    'log_type': 'api_transaction',
                    'storage': 'ds',
                    'data': {
                        'candidate_id': payload['candidate_id'],
                        'endpoint': 'express_interest_job',
                        'job_id': payload['job_id'],
                        'rank_info': rank_info,
                        'query': query,
                        'type': type,
                        'event': 'Jobs: interest'

                    }
                }
                self.logger.log_metrics(logging_payload)
                return {'response': True}
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        else:
            return {'response': False, 'message': 'Unable to Express Interest', 'status_code': result.status_code}

    def list_interested_job(self, candidate_id, headers):
        """
        This method used for fetching interested jobs of corresponding candidate
        """
        return_result = {}
        result = self.requests.get \
            ('{}/interested_jobs/{}'.format(str(self.platform_url), candidate_id),
             headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_200_OK:
            return_result['results'] = result.json()['results']
            return_result['success'] = result.json()['success']
            return_result['status_code'] = result.status_code
            return return_result
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'success': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'success': False, 'message': 'Bad Request', 'status_code': result.status_code}
        else:
            return {'success': False, 'message': 'Unable to Fetch Interested jobs', 'status_code': result.status_code}

