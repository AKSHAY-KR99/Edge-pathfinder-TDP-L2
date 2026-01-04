"""job_search_controller module"""

from utils.status import Status

from controllers.policy_config.policy_config_controller import PolicyConfigController
import json


class JobSearchController:
    """This is a class for job controller."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def search_for_jobs(self, payload, headers):
        """Returns results for job_search"""
        headers = {"USER-ACCESS-TOKEN": headers['User-Access-Token'], "TENANT-ID": headers['Tenant-Id'], "CLIENT-ID":headers['Client-Id']}
        policy_candidate_payload = self.requests.get(
            '{}/candidate_metadata/{}'.format(
                str(self.platform_url),
                payload['candidate_id']),
            headers=headers, allow_redirects=True
        )
        if policy_candidate_payload.status_code == Status.HTTP_200_OK:
            policy_candidate_payload = policy_candidate_payload.json()
        elif policy_candidate_payload.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {
                'response': False,
                'message': 'Session has expired',
                'status_code': policy_candidate_payload.status_code
            }
        else:
            return {
                'response': False,
                'message': 'Unable to fetch candidate metadata',
                'status_code': policy_candidate_payload.status_code
            }
        results = self.requests.post\
            ('{}/job_search'.format(str(self.platform_url)), data=json.dumps(payload),
                                     headers={**self.headers, **headers}, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            print(return_results,flush=True)
            if return_results['response']:
                return_results = results.json()
                for job_results in return_results["results"]:
                    job_results["policy_responses"] = job_results['messages']
                    del job_results['messages']

                final_result = return_results
                logging_payload = {
                    'client_id': self.client_id,
                    'app_id': self.app_id,
                    'product_id': self.product_id,
                    'log_type': 'api_transaction',
                    'storage': 'ds',
                    'data': {
                        'candidate_id': payload['candidate_id'],
                        'endpoint': 'job_search',
                        'results_count': len(return_results["results"]),
                        'query': payload['query'],
                        'location': payload['location'],
                        'rank_info':payload.get('rank_info', None),
                        'feedback_info': payload.get('feedback_info', None)
                    }
                }
                self.logger.log_metrics(logging_payload)
                return final_result
            return {'response': False, 'message': 'No Jobs Found'}
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': results.status_code}
        else:
            return {'response': False, 'message': 'No Jobs Found', 'status_code': results.status_code}

    def check_job_status(self, status, policy_status):
        if status == 'available' and policy_status is True:
            return True
        elif status == 'interested' and policy_status is True:
            return False
        elif status == 'applied' and policy_status is True:
            return False
        elif policy_status is False:
            return False
