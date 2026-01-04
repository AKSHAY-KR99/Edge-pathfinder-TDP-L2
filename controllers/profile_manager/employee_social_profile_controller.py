"""employee_social_profile_controller module"""

import json

from utils.status import Status


class EmployeeSocialProfileController:
    """This is a class for employee social profile."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']

    def update_employee_social_profile(self, **data):
        """PUT method for employee_social_profile_controller"""
        headers = data['headers']
        del data['headers']
        result = self.requests.put\
            ('{}/social_profile'.format(str(self.platform_url)),
                     data=json.dumps(data), headers=headers, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            return result.json()
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        else:
            return {
                'response': False,
                'message': 'Social Profile could not be updated',
                'status_code': result.status_code
            }
