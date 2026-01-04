"""employee skills_controller"""

import json

from exceptions.pathfinder_error import ErrorMessage, ErrorCode
from exceptions.pathfinder_exception import PathfinderUnauthorizedException, CustomException
from utils.status import Status


class Skills:
    """This is a class for employee skills_controller."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def get_all_employee_skills(self, candidate_id, headers):
        """ GET method for all_employee_skills"""

        response = self.requests.get('{}/skill/{}'.format(
            str(self.platform_url), candidate_id), headers=headers, allow_redirects=True
        )
        if response.status_code == Status.HTTP_200_OK:
            return response.json()['results']
        elif response.status_code == Status.HTTP_401_UNAUTHORIZED:
            raise PathfinderUnauthorizedException(ErrorMessage.SESSION_EXPIRED, ErrorCode.SESSION_EXPIRED)
        else:
            error = response.json()
            raise CustomException(error['message'], error['code'])

    def save_new_skill(self, data, headers):
        """POST method for new_emp_skills."""
        response = self.requests.post('{}/skill'.format(
            str(self.platform_url)), data=json.dumps(data),
            headers={**self.headers, **headers}, allow_redirects=True
        )
        if response.status_code == Status.HTTP_201_CREATED:
            response_data = response.json()['results']
            self._log_metrics('add_new_skill', response_data)
            return response_data
        elif response.status_code == Status.HTTP_401_UNAUTHORIZED:
            raise PathfinderUnauthorizedException(ErrorMessage.SESSION_EXPIRED, ErrorCode.SESSION_EXPIRED)
        else:
            error = response.json()
            raise CustomException(error['message'], error['code'])

    def update_skill(self, data, headers):
        """PUT method to update_skill."""
        response = self.requests.put('{}/skill'.format(
            str(self.platform_url)), data=json.dumps(data),
            headers={**self.headers, **headers}, allow_redirects=True
        )
        if response.status_code == Status.HTTP_201_CREATED:
            response_data = response.json()['results']
            self._log_metrics('update_skill', response_data)
            return response_data
        elif response.status_code == Status.HTTP_401_UNAUTHORIZED:
            raise PathfinderUnauthorizedException(ErrorMessage.SESSION_EXPIRED, ErrorCode.SESSION_EXPIRED)
        else:
            error = response.json()
            raise CustomException(error['message'], error['code'])

    def delete_skill(self, skill_id, headers):
        """" DELETE method to delete the skills."""
        response = self.requests.delete('{}/skill/{}'.format(
            str(self.platform_url), skill_id), headers=headers, allow_redirects=True
        )
        if response.status_code == Status.HTTP_200_OK:
            self._log_metrics('delete_skill', skill_id)
            return response.json()['results']
        elif response.status_code == Status.HTTP_401_UNAUTHORIZED:
            raise PathfinderUnauthorizedException(ErrorMessage.SESSION_EXPIRED, ErrorCode.SESSION_EXPIRED)
        else:
            error = response.json()
            raise CustomException(error['message'], error['code'])

    def _log_metrics(self, endpoint: str, data):
        logging_payload = {
            'client_id': self.client_id,
            'app_id': self.app_id,
            'product_id': self.product_id,
            'log_type': 'api_transaction',
            'storage': 'ds',
            'data': {
                'endpoint': endpoint,
                'data': data
            }
        }
        self.logger.log_metrics(logging_payload)
