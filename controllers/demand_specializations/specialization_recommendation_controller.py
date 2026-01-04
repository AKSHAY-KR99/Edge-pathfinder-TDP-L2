"""specialization_recommendation_controller module"""

from utils.status import Status


class SpecializationRecommendationController:
    """This is a class for specialization recommendation."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_special_recommendation(self, candidate_id, headers):
        """returns special_recommendation"""
        results = self.requests.get\
            ('{}/fetch_specialization_recommendations/{}'.format(str(self.platform_url), candidate_id), headers=headers,
             allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        return {
            'response': False,
            'message': 'Unable to fetch specialization recommendations',
            'status_code': results.status_code
        }
