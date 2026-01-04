"""fetch_bookmarked_career_paths_controller module"""

from utils.status import Status


class FetchBookmarkedCareerPathsController:
    """
    This is a class for fetch bookmarked career path.
    """

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_bookmarked_career_path(self, candidate_id, headers):
        """ Returns bookmarked career path"""
        results = self.requests.get \
            ('{}/fetch_bookmarked_career/{}'.format(str(self.platform_url), candidate_id), headers=headers,
             allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        return {'response': False, 'message': 'No Bookmarked Career Path Found', 'status_code': results.status_code}
