import json
import mimetypes
from base64 import b64decode

from utils.status import Status


class UploadPictureController:
    """This is a class for upload picture controller."""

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

    def upload_picture(self, candidate_id, encoded_picture, file_ext, headers):
        """method for upload_resume"""
        data = {
            'picture': encoded_picture,
            'candidate_id': candidate_id,
            'extension_type': file_ext
        }
        result = self.requests.post('{}/picture'.format(str(self.platform_url)), data=json.dumps(data),
                                    headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            return result.json()
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        else:
            return {
                'response': False,
                'message': 'Unable to Upload Picture',
                'status_code': result.status_code
            }
