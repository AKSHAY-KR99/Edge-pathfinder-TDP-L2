"""fetch_role_details module"""

from utils.status import Status


class RoleDetailsController:
    """This is a class for fetch role details."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_MASTERS_URL']

    def get_role_details(self, role_id, headers):
        """Returns role_details result"""
        results = self.requests.get\
            ('{}/role/{}'.format(str(self.platform_url), role_id), headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        return {'response': False, 'message': 'No Role Details Found', 'status_code': results.status_code}
