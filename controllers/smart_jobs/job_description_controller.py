"""job_description_controller module"""

from utils.status import Status


class JobDescriptionController:
    """This is a class for job description controller."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_job_description(self, job_id, headers):
        """Returns job_description results"""
        results = self.requests.get\
            ('{}/job_description/{}'.format(str(self.platform_url), job_id), headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            del return_results['response']
            return_results['response'] = True
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        else:
            return {'response': False, 'message': 'No Job Description Found', 'status_code': results.status_code}
