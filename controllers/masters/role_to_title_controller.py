

from utils.status import Status


class RoleToTitleController:

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_MASTERS_URL']

    def fetch_role_to_title_recommendations(self, role, headers):
        result = self.requests.get('{}/role_to_title/{}'.format(str(self.platform_url), role), headers=headers
                                   , allow_redirects=True)
        if result.status_code == Status.HTTP_200_OK:
            return result.json()
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        else:
            return {'response': False, 'message': 'Unable to fetch titles for given role', 'status_code': result.status_code}