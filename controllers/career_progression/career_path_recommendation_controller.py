"""career_path_recommendation_controller module"""
from utils.status import Status


class CareerPathRecommendationsController:
    """
    This is a class for career path recommendation.
    """

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_career_path_recommendation(self, candidate_id, headers):
        """ Returns career_path_recommendations"""
        results = self.requests.get \
            ('{}/career_path_by_role/{}'.format(str(self.platform_url),
                                                   candidate_id), headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        else:
            return {
                'response': False,
                'message': 'Unable to fetch Career Path Recommendations',
                'status_code': results.status_code
            }
