"""interested_career_path_controller module"""

from utils.status import Status


class InterestedCareerPathController:
    """
    This is a class for interested career path.
    """

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_interested_career_path(self, candidate_id, headers):
        """ Returns interested career path"""
        results = self.requests.get \
            ('{}/interested_career_path/{}'.format(str(self.platform_url),
                                                   candidate_id), headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': results.status_code}
        return {'response': False, 'message': 'No Interested Career Path Found', 'status_code': results.status_code}
