"""applied_jobs_controller module"""

from utils.status import Status


class AppliedJobsController:
    """This is a class for applied jobs controller."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_applied_jobs(self, candidate_id, headers):
        """Returns the applied jobs results"""
        results = self.requests.get\
            ('{}/applied_jobs/{}'.format(str(self.platform_url), candidate_id), headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            del return_results['response']
            return_results['response'] = True
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        return {'response': False, 'message': 'No Applied Jobs Found', 'status_code': results.status_code}

    def get_applied_job_status(self, candidate_id, job_id, headers):
        """Returns the applied job status"""
        results = self.requests.get\
            ('{}/applied_jobs/{}/{}'.format(str(self.platform_url), candidate_id, job_id), headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            del return_results['response']
            return_results['response'] = True
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        return {'response': False, 'message': 'No Applied Jobs Found', 'status_code': results.status_code}

