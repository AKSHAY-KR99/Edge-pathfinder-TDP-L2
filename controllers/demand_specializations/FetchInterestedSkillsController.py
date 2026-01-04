

from utils.status import Status


class FetchInterestedSkillsController:

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def fetch_interested_in_skills(self, candidate_id: str, headers):
        results = self.requests.get('{}/fetch_interested_skills/{}'.format(str(self.platform_url), candidate_id), headers=headers
                                    , allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'candidate_id': candidate_id,
                    'endpoint': 'fetch_interested_specializations',
                    'results': return_results['results']
                }
            }
            self.logger.log_metrics(logging_payload)
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        return {'response': False, 'message': 'Unable to fetch Interested Skills', 'status_code': results.status_code}
