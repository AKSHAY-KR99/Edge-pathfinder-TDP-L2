"""applicable_domains_controller module"""


import json

from utils.status import Status


class ApplicableDomainController:
    """This is a class for applicable domain."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def get_applicable_domain_by_id(self, candidate_id, headers):
        """returns applicable ddomain by id"""
        result = self.requests.get\
            ('{}/applicable_domains/{}'.format(str(self.platform_url), candidate_id), headers={**self.headers, **headers}
             , allow_redirects=True)
        if result.status_code == Status.HTTP_200_OK:
            results = result.json()
            results['response'] = True
            return results
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        return {'response': False, 'message': 'No Applicable Domains Found', 'status_code': result.status_code}

    def add_applicable_domains(self, data, headers):
        """method for add applicable_domains"""
        result = self.requests.post\
            ('{}/applicable_domains'.format(str(self.platform_url)), data=json.dumps(data),
                                    headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            return_result = result.json()
            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'endpoint': 'add_applicable_domains',
                    'data': data
                }
            }
            self.logger.log_metrics(logging_payload)
            if return_result['response'] == 'success':
                return {'response': True}
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        else:
            return {
                'response': False,
                'message': 'Unable to update applicable domain',
                'status_code': result.status_code
            }

