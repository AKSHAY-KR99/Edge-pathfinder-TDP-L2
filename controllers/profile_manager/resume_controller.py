"""resume_controller module"""

import json
import mimetypes
from base64 import b64decode

from exceptions.pathfinder_error import ErrorMessage, ErrorCode
from exceptions.pathfinder_exception import PathfinderUnauthorizedException, CustomException
from utils.status import Status


class ResumeController:
    """This is a class for resume controller."""

    def __init__(self, allowed_mime_types=None, allowed_file_size=None):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.allowed_mime_types = (
            allowed_mime_types  # if None, considered all types are allowed
        )
        self.allowed_file_size = allowed_file_size

    def _validate_type(self, content_type):
        """method for validate_type"""
        if self.allowed_mime_types:
            if content_type not in self.allowed_mime_types:
                return {'response': False, 'message': 'File type is not allowed'}
            return {'response': False, 'message': 'File type is not allowed'}
        return {'response': True}

    def _validate_size(self, data):
        """method for validate_size"""
        size_in_bytes = len(data) / 1.37  # since base64 is 137% of actual bytes

        if self.allowed_file_size:
            if size_in_bytes > self.allowed_file_size:
                return {'response': False, 'message': 'File is too large.'}
            return {'response': False, 'message': 'File is too large.'}
        return {'response': True}

    def _validate_content_format(self, file_name):
        """method for validate_content_format"""
        content_type = mimetypes.guess_type(file_name)
        check_type = self._validate_type(content_type[0])
        if not check_type['response']:
            return check_type
        return {'response': True,
                'file_ext': mimetypes.guess_extension(content_type[0])}

    def _get_validated_data(self, file_name, data):
        """method for get_validated_data"""
        if data:
            # size_validation = self._validate_size(data)
            # if not size_validation['response']:
            #     return size_validation
            format_validation = self._validate_content_format(file_name)
            if not format_validation['response']:
                return format_validation
            return {'response': True, 'file_ext': format_validation['file_ext']}
        return {'response': False, 'message': 'Base64 data not provided'}

    def save_file(self, container="images", file_name="test.png", data=None):
        """method for save_file"""

        # print("Data received is ", file)
        base64_data = self._get_validated_data(file_name, data)

        # if data:

        #     base64_data = data.split(",")

        #     self._validate_content_format(file_name, base64_data)

        # else:
        #     raise Exception("Base64 data not provided")

        file_path = "static/{}/{}".format(
            container, file_name
        )  # to test dev env local storage
        try:
            with open(file_path, "wb") as fh:
                fh.write(b64decode(base64_data))  # base64_data[1]

                url_created = "https://edge--dev--tdp-ce.hirealchemy.com/api/static/{}/{}".format(
                    container, file_name
                )
                return url_created

        except Exception as error:
            # logger.error("Error while handling file %s", error)
            raise

    def upload_resume(self, candidate_id, encoded_resume, file_name, headers):
        """method for upload_resume"""
        # validation = self._get_validated_data(file_name, encoded_resume)
        # if validation['response']:
        content_type = mimetypes.guess_type(file_name)
        file_ext = mimetypes.guess_extension(content_type[0])
        data = {
            'resume_text': encoded_resume,
            'candidate_id': candidate_id,
            'extension_type': file_ext,
            'file_name': file_name
        }
        result = self.requests.post('{}/resume'.format(str(self.platform_url)), data=json.dumps(data),
                                    headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            return result.json()
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        else:
            return {'response': False, 'message': 'Unable to Parse Resume', 'status_code': result.status_code}
        # return validation

    def get_resume(self, candidate_id, headers):
        """method for get_resume"""

        data = {
            'resume_text': "",
            'candidate_id': candidate_id,
            'extension_type': "",
            'file_name': ""
        }
        result = self.requests.post('{}/resume'.format(str(self.platform_url)), data=json.dumps(data),
                                    headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            return result.json()
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        else:
            return {'response': False, 'message': 'Unable to Parse Resume', 'status_code': result.status_code}
        # return validation

    def update_candidate_onboarding_status(self, payload, headers):
        result = self.requests.put('{}/resume'.format(str(self.platform_url)), data=json.dumps(payload),
                                   headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            return result.json()
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        else:
            return {'response': False, 'message': 'Unable to Update Candidate Status', 'status_code': result.status_code}

    def delete_candidate_resume(self, candidate_id, headers):

        response = self.requests.delete('{}/resume/{}'.format(str(self.platform_url),candidate_id),
                                      headers={**self.headers, **headers})
        if response.status_code == Status.HTTP_201_CREATED:

            employee = self.requests.get \
                ('{}/candidate/{}'.format(str(self.platform_url), candidate_id),headers=headers,allow_redirects=True)
            if employee.status_code == Status.HTTP_200_OK:
                employee_data = employee.json()['results'][0]
                employee_data['resume_url'] = None
                del employee_data['id']
                # del employee_data['resume_size']
                # del employee_data['resume_uploaded_name']
                # del employee_data['resume_uploaded_date']
                employee_data['resume_size'] = ""
                employee_data['resume_uploaded_name'] = ""
                employee_data['resume_uploaded_date'] = ""
                del employee_data['grade']
                del employee_data['city']
                del employee_data['state']
                del employee_data['role_name']
                del employee_data['sub_grade']
                result = self.requests.put('{}/candidate'.format(str(self.platform_url)),
                                           data=json.dumps(employee_data),
                                           headers={**self.headers, **headers}, allow_redirects=True)
                if result.status_code == Status.HTTP_201_CREATED:
                    return {'response':True}
        elif response.status_code == Status.HTTP_401_UNAUTHORIZED:
            raise PathfinderUnauthorizedException(ErrorMessage.SESSION_EXPIRED, ErrorCode.SESSION_EXPIRED)
        else:
            error = response.json()
            raise CustomException(error['message'], error['code'])


