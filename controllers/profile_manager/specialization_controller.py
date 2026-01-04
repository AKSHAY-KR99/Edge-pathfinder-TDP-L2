"""specialization_controller"""

from utils.status import Status


class SpecializationController:
    """" This is a class for employee specialization_controller"""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def get_specializations_by_id(self, candidate_id, headers):
        """GET method for employee_specialization"""

        result = self.requests.\
            get('{}/specialization/{}'.format(str(self.platform_url), candidate_id), headers=headers
                , allow_redirects=True)
        formatted_response = dict()
        if result.status_code == Status.HTTP_200_OK:
            specialization_data = result.json()
            formatted_specialization_data = []
            for spec in specialization_data['results']:
                temp_cert = spec
                formatted_specialization_data.append(temp_cert)
            formatted_response['response'] = True
            formatted_response['data'] = formatted_specialization_data
            formatted_response['status_code'] = result.status_code
            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'data': formatted_specialization_data,
                    'endpoint': 'acquired_specialization'
                }
            }
            self.logger.log_metrics(logging_payload)
            return formatted_response
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        else:
            return {
                'response': False,
                'message': 'Unable to fetch Specialization',
                'status_code': result.status_code
            }
