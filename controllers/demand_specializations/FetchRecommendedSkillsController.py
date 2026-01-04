

from utils.status import Status


class FetchRecommendedSkillsController:

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def fetch_recommended_skills(self, candidate_id: str, headers):
        results = self.requests.get('{}/skill_recommendations/{}'.format(str(self.platform_url), candidate_id), headers=headers
                                    , allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return_results['response'] = True
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        return {'response': False, 'message': 'Unable to fetch Recommended Skills', 'status_code': results.status_code}

