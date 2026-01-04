"""fetch_role_specialization module"""

from utils.status import Status


class FetchRoleSpecializationController:
    """
    This is a class for fetch role specialization.
    """

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_role_specialization(self, candidate_id, role_name, headers):
        """ Returns role specialization"""
        results = self.requests.get \
            ('{}/fetch_role_specializations/{}/{}'.format(str(self.platform_url), candidate_id, role_name), headers=headers
             , allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        return {'response': False, 'message': 'No Role Specialization Found', 'status_code': results.status_code}
