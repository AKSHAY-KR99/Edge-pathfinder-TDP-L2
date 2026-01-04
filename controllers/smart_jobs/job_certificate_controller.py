"""job_certificate_controller module"""

from utils.status import Status


class JobCertificateController:
    """This is a class for job certificate controller"""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_job_certificate(self, job_id, headers):
        """Returns job_certificate results"""
        results = self.requests.get\
            ('{}/job_certificate/{}'.format(str(self.platform_url), job_id), headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            del return_results['response']
            return_results['response'] = True
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        else:
            return {'response': False, 'message': 'No Job Certificate Found', 'status_code': results.status_code}
