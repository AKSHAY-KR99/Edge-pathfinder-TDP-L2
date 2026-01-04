"""revoke_interest_in_role_controller module"""
import json

from utils.status import Status


class RevokeInterestRoleController:
    """ Candidate can express his interest in role. """

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']

    def revoke_interest_role(self, payload, headers):
        """method for revoke interest in role"""
        result = self.requests.post\
            ('{}/revoke_interest_career_path'.format(str(self.platform_url)), data=json.dumps(payload),
                                    headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            return_result = result.json()
            if return_result['response'] == 'success':
                return {'response': True}
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        return {'response': False, 'message': 'Unable to revoke interest', 'status_code': result.status_code}
