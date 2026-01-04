"""profile_completion_controller"""

from utils.status import Status


class ProfileCompletionController:
    """This is a class for profile_completion_controller."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_profile_completion_details(self, candidate_id, headers):
        """GET method for get_profile_completion_details."""
        result = self.requests.get\
            ('{}/profile_completion/{}'.format(str(self.platform_url), candidate_id), headers=headers, allow_redirects=True)
        if result.status_code == Status.HTTP_200_OK:
            data = result.json()
            data['results']['response'] = True
            return data['results']
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        else:
            return {
                'response': False,
                'message': 'Profile Completion could not be computed',
                'status_code': result.status_code
            }
