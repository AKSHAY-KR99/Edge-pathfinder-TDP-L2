""" employee specialization_controller"""

import json

from utils.status import Status


class VisaDetailsController:
    """ This is a class for employee_visa_controller."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def get_visa_details_by_id(self, candidate_id, headers):
        """ GET Method for visa details."""
        result = self.requests.\
            get('{}/visa_details/{}'.format(str(self.platform_url), candidate_id), headers=headers, allow_redirects=True)
        if result.status_code == Status.HTTP_200_OK:
            data = result.json()
            formatted_output = list()
            for result in data['results']:
                formatted_output.append(result)
            return formatted_output
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        else:
            return False

    def save_new_visa_details(self, **data):
        """ POST Method for creating new_visa_details"""
        headers = data['headers']
        del data['id']
        del data['headers']
        new_visa_details = self.requests.post\
            ('{}/visa_details'.format(str(self.platform_url)), data=json.dumps(data),
                                              headers=headers, allow_redirects=True)
        if new_visa_details.json()['response'] == 'success':
            visa_data = new_visa_details.json()
            data['id'] = visa_data['results']['id']
            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'endpoint': 'save_new_visa_details',
                    'data': data
                }
            }
            self.logger.log_metrics(logging_payload)
            if new_visa_details.status_code == Status.HTTP_201_CREATED:
                return {'response': True, 'data': data, 'status_code' :  Status.HTTP_201_CREATED}
            elif new_visa_details.status_code == Status.HTTP_200_OK:
                return {'response': True, 'data': data, 'status_code' :  Status.HTTP_200_OK}
        elif new_visa_details.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': new_visa_details.status_code}
        elif new_visa_details.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': new_visa_details.status_code}
        else:
            return {
                'response': False,
                'message': 'Visa Details could not be added',
                'status_code': new_visa_details.status_code
            }

    def update_visa_details(self, **data):
        """ PUT method for updating visa_details"""
        headers = data['headers']
        del data['headers']
        new_new_visa_details_profile = self.requests.put\
            ('{}/visa_details'.format(str(self.platform_url)),
             data=json.dumps(data), headers=headers, allow_redirects=True)
        if new_new_visa_details_profile.status_code == Status.HTTP_200_OK:
            visa_data = new_new_visa_details_profile.json()
            data['id'] = visa_data['results']['id']
            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'endpoint': 'update_visa_details',
                    'data': data
                }
            }
            self.logger.log_metrics(logging_payload)
            return {'response': True, 'data': data, 'status_code' : Status.HTTP_200_OK}
        elif new_new_visa_details_profile.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {
                'response': False,
                'message': 'Session has expired',
                'status_code': new_new_visa_details_profile.status_code
            }
        elif new_new_visa_details_profile.status_code == Status.HTTP_400_BAD_REQUEST:
            return {
                'response': False,
                'message': 'Bad Request',
                'status_code': new_new_visa_details_profile.status_code
            }
        else:
            return {
                'response': False,
                'message': 'Visa Details could not be updated',
                'status_code': new_new_visa_details_profile.status_code
            }

    def delete_visa_details(self, visa_id, headers):
        result = self.requests.delete('{}/visa_details/{}'.format(str(self.platform_url), visa_id), headers=headers
                                      , allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'endpoint': 'delete_visa_details',
                    'data': visa_id
                }
            }
            self.logger.log_metrics(logging_payload)
            return result.json()
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {
                'response': False,
                'message': 'Session has expired',
                'status_code': result.status_code
            }
        else:
            return {'response': False, 'message': 'Unable to Delete Visa Details', 'status_code': result.status_code}
