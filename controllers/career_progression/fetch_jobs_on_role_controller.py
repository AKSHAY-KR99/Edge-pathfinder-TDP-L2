"""fetch_jobs_on_role_controller module"""

from utils.status import Status


class FetchJobsOnRoleController:
    """This is a class for fetch jobs on role."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_jobs_on_role(self, role_id, candidate_id, headers):
        """Returns jobs_on_role result"""
        results = self.requests.get\
            ('{}/jobs_on_role/{}/{}'.format(str(self.platform_url), role_id, candidate_id),
             headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            del return_results['response']
            return_results['response'] = True
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        return {'response': False, 'message': 'No Jobs On Role Found', 'status_code': results.status_code}
