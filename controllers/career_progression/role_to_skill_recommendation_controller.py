"""role to skill recommendation controller module"""
import json

from utils.status import Status


class RoleToSkillRecommendationsController:
    """This is a class for fetch role details."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']

    def get_role_to_skill_recommendations(self, role_name, candidate_id, headers):
        """Returns role_to_skill_recommendations result"""
        results = self.requests.get\
            ('{}/role_to_skill/{}/{}'.format(str(self.platform_url), role_name, candidate_id), headers=headers
             , allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        return {
            'response': False,
            'message': 'No Role To Skill Recommendations Found',
            'status_code': results.status_code
        }

    def add_title_to_skill(self, payload, headers):
        results = self.requests.post(
            '{}/candidate_role_skills'.format(str(self.platform_url)), data=json.dumps(payload),
            headers={**self.headers, **headers}, allow_redirects=True
        )
        if results.status_code == Status.HTTP_201_CREATED:
            return_result = results.json()
            if return_result['response'] == 'success':
                return {'response': True}
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': results.status_code}
        return {
            'response': False,
            'message': 'Unable to add title to specified role',
            'status_code': results.status_code
        }
