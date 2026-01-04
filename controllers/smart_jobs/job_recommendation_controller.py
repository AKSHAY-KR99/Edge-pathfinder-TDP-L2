"""job_recommendation_controller module"""

from utils.status import Status

from controllers.policy_config.policy_config_controller import PolicyConfigController


class JobRecommendationController:
    """This is a class for job recommendation."""

    def __init__(self):
        from app import app, policy_notifications
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def get_job_recommendation(self, candidate_id, pg_no, headers):
        """GET method for job_recommendation"""
        headers = {"USER-ACCESS-TOKEN": headers['User-Access-Token'], "TENANT-ID": headers['Tenant-Id'], "CLIENT-ID":headers['Client-Id']}
        policy_candidate_payload = self.requests.get\
            ('{}/candidate_metadata/{}'.format(str(self.platform_url),
                                               candidate_id), headers=headers, allow_redirects=True)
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

        results = self.requests.get\
            ('{}/job_recommendations/{}/{}'.format(str(self.platform_url),
                                                   candidate_id, str(pg_no)), headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            del return_results['response']

            return_results = results.json()
            print(return_results, flush=True)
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
                        'candidate_id': candidate_id,
                        'pg_no': pg_no,
                        'endpoint': 'all_jobs',
                        'results_count': len(return_results["results"])
                    }
                }
                self.logger.log_metrics(logging_payload)
                return final_result
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        else:
            return {'response': False, 'message': 'No Job Recommendations Found', 'status_code': results.status_code}

    def check_job_status(self, status, policy_status):
        if status == 'available' and policy_status is True:
            return True
        elif status == 'interested' and policy_status is True:
            return False
        elif status == 'applied' and policy_status is True:
            return False
        elif policy_status is False:
            return False
