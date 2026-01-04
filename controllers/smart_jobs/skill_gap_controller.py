"""skill_gap_controller module"""

from utils.status import Status


class SkillGapController:
    """This is a class for skill gap coontroller."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_skill_gap_analysis(self, candidate_id, job_id, headers):
        """Returns skill_gap_analysis results"""
        results = self.requests.get\
            ('{}/skill_gap/{}/{}'.format(str(self.platform_url), candidate_id, job_id), headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
