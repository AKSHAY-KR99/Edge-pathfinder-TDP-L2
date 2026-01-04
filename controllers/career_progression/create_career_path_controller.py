"""create_career_path_controller module"""

import json

from utils.status import Status


class CreateCareerPathController:
    """This is a class for create career path."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def create_career_path(self, payload, headers):
        """method for create_career_path"""
        result = self.requests.get\
            ('{}/career_path_predictions/{}/{}/{}'.format(str(self.platform_url), payload['candidate_id'],
                                                     payload['current_role'], payload['aspired_role']),
             headers={"User-Access-Token": headers['User-Access-Token'], "TENANT-ID": headers['Tenant-Id'], "CLIENT-ID":headers['Client-Id']}
             , allow_redirects=True)
        if result.status_code == Status.HTTP_200_OK:
            return_result = result.json()
            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'candidate_id': payload['candidate_id'],
                    'endpoint': 'create_career_path',
                    'current_role': payload['current_role'],
                    'aspired_role': payload['aspired_role']
                }
            }
            self.logger.log_metrics(logging_payload)
            return return_result
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        return {'response': False, 'message': 'Unable to fetch Create Career Path', 'status_code': result.status_code}
