"""certification controller module"""


import json

from exceptions.pathfinder_error import ErrorMessage, ErrorCode
from exceptions.pathfinder_exception import PathfinderUnauthorizedException, CustomException
from utils.status import Status

from controllers.profile_manager.resume_controller import ResumeController


class Certification:
    """This is a class for certification."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def save_image(self, file_name, file, headers):
        """method for save_images"""
        blob = ResumeController(
            allowed_mime_types=["image/png", "image/jpg", "image/jpeg"],
            allowed_file_size=2000000,  # Max file size allowed is 2MB.
        )
        saved_file_url = blob.save_file(
            container="images", file_name=file_name, data=file,
        )
        return saved_file_url

    def check_file(self, certificate_data, headers):
        """method for check file"""
        saved_file_url = None

        if "file" in certificate_data:
            file_name = certificate_data.pop("file_name")
            file = certificate_data.pop("file")
            saved_file_url = self.save_image(file_name, file, headers)
        return saved_file_url

    def get_employee_certificates_by_id(self, candidate_id, headers):
        """returns employee_certificates_by candidate_id"""
        response = self.requests.get('{}/certificate/{}'.format(
            str(self.platform_url), candidate_id), headers=headers, allow_redirects=True
        )
        if response.status_code == Status.HTTP_200_OK:
            return response.json()['results']
        elif response.status_code == Status.HTTP_401_UNAUTHORIZED:
            raise PathfinderUnauthorizedException(ErrorMessage.SESSION_EXPIRED, ErrorCode.SESSION_EXPIRED)
        else:
            error = response.json()
            raise CustomException(error['message'], error['code'])

    def save_new_certificate(self, data, headers):
        """method for save_new_certificates"""
        response = self.requests.post('{}/certificate'.format(
            str(self.platform_url)), json=data,
            headers={**self.headers, **headers}, allow_redirects=True
        )
        if response.json().get('success'):
            response_data = response.json()
            self._log_metrics('save_new_certificate', response_data)
            if response.status_code == Status.HTTP_201_CREATED:
                return {'response': True, 'data': response_data, 'status_code': Status.HTTP_201_CREATED}
            elif response.status_code == Status.HTTP_200_OK:
                return {'response': True, 'data': response_data, 'status_code': Status.HTTP_200_OK}
        elif response.status_code == Status.HTTP_401_UNAUTHORIZED:
            raise PathfinderUnauthorizedException(ErrorMessage.SESSION_EXPIRED, ErrorCode.SESSION_EXPIRED)
        else:
            error = response.json()
            raise CustomException(error['message'], error['code'])

    def update_certificate(self, data, headers):
        """PUT method for update_certificates"""
        response = self.requests.put('{}/certificate'.format(
            str(self.platform_url)), json=data,
            headers={**self.headers, **headers}, allow_redirects=True
        )
        if response.status_code == Status.HTTP_200_OK:
            response_data = response.json()
            self._log_metrics('update_certificate', response_data)
            return {'response': True, 'data': response_data, 'status_code': Status.HTTP_200_OK}
        elif response.status_code == Status.HTTP_401_UNAUTHORIZED:
            raise PathfinderUnauthorizedException(ErrorMessage.SESSION_EXPIRED, ErrorCode.SESSION_EXPIRED)
        else:
            error = response.json()
            raise CustomException(error['message'], error['code'])

    def delete_certification(self, certification_id, headers):
        response = self.requests.delete('{}/certificate/{}'.format(
            str(self.platform_url), certification_id), headers=headers, allow_redirects=True
        )
        if response.status_code == Status.HTTP_200_OK:
            self._log_metrics('delete_certification', certification_id)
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