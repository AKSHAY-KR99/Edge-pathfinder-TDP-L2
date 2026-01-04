

from utils.status import Status


class ResumeDownloadController:

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_MASTERS_URL']

    def download_resume(self, candidate_id, headers):
        results = self.requests.get('{}/download_resume/{}'.format(str(self.platform_url), candidate_id), headers=headers
                                    , allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return results.json()
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        else:
            return {'response': False, 'message': 'Unable to fetch resume', 'status_code': results.status_code}
