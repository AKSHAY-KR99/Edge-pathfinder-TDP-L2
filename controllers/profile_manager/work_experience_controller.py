"""Work_experience_controller"""

import json

from exceptions.pathfinder_error import ErrorMessage, ErrorCode
from exceptions.pathfinder_exception import PathfinderUnauthorizedException, CustomException
from utils.status import Status


class WorkExperience:
    "This is a class for employee work_experience."

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def get_employee_work_experience_by_id(self, candidate_id, headers):
        """ GET method for employee_work_experience."""
        result = self.requests.get\
            ('{}/work_experience/{}'.format(str(self.platform_url), candidate_id), headers=headers, allow_redirects=True)
        formatted_response = dict()
        if result.status_code == Status.HTTP_200_OK:
            work_experience_data = result.json()
            formatted_work_experience_data = []
            for cert in work_experience_data['results']:
                formatted_work_experience_data.append(cert)
            formatted_response['response'] = True
            formatted_response['data'] = formatted_work_experience_data
            formatted_response['status_code'] = result.status_code
            return formatted_response
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        else:
            return {
                'response': False,
                'message': 'Unable to fetch Work Experience',
                'status_code': result.status_code
            }

    def save_new_work_experience(self, data, headers):
        """ POST method for new_work_experience."""
        response = self.requests.post\
            ('{}/work_experience'.format(str(self.platform_url)), json=data,
                                    headers={**self.headers, **headers}, allow_redirects=True)
        if response.status_code == Status.HTTP_200_OK:
            work_experience_result = response.json()
            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'endpoint': 'save_new_work_experience',
                    'data': data
                }
            }
            self.logger.log_metrics(logging_payload)
            return work_experience_result
        elif response.status_code == Status.HTTP_401_UNAUTHORIZED:
            raise PathfinderUnauthorizedException(ErrorMessage.SESSION_EXPIRED, ErrorCode.SESSION_EXPIRED)
        else:
            error = response.json()
            raise CustomException(error['message'], error['code'])

    def update_work_experience(self, data, headers):
        """ PUT method for update_work_experience."""
        response = self.requests.put\
            ('{}/work_experience'.format(str(self.platform_url)), json=data,
                                   headers={**self.headers, **headers}, allow_redirects=True)
        if response.status_code == Status.HTTP_200_OK:
            work_experience_result = response.json()

            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'endpoint': 'update_work_experience',
                    'data': data
                }
            }
            self.logger.log_metrics(logging_payload)

            return work_experience_result
        elif response.status_code == Status.HTTP_401_UNAUTHORIZED:
            raise PathfinderUnauthorizedException(ErrorMessage.SESSION_EXPIRED, ErrorCode.SESSION_EXPIRED)
        else:
            error = response.json()
            raise CustomException(error['message'], error['code'])

    def delete_work_experience(self, work_experience_id, headers):
        result = self.requests.delete('{}/work_experience/{}'.format(str(self.platform_url), work_experience_id), headers=headers
                                      , allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'endpoint': 'delete_work_experience ',
                    'data': work_experience_id
                }
            }
            self.logger.log_metrics(logging_payload)
            return result.json()
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        else:
            return {'response': False, 'message': 'Unable to Delete Work Experience', 'status_code': result.status_code}
