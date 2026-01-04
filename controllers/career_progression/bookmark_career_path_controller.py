"""bookmark_career_path_controller module"""

import json

from utils.status import Status


class BookmarkCareerPathController:
    """This is a class for bookmark career path."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def bookmark_career_path(self, payload, headers):
        """method for bookmark_career_path"""
        result = self.requests.post(
            '{}/bookmark_career'.format(str(self.platform_url)),
            data=json.dumps(payload), headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            return_result = result.json()
            if return_result['response'] == 'success':
                career_path_trends_info = return_result['result']
                skills = [i['skill_name'] for i in career_path_trends_info['skills']['results']]
                logging_payload = {
                    'client_id': self.client_id,
                    'app_id': self.app_id,
                    'product_id': self.product_id,
                    'log_type': 'api_transaction',
                    'storage': 'ds',
                    'data': {
                        'candidate_id': payload['candidate_id'],
                        'endpoint': 'bookmark_career_paths',
                        'role_id': payload['role_id'],
                        'role_name': payload['role_name'],
                        "no_of_jobs": career_path_trends_info['no_of_jobs']['results'],
                        "no_of_people_similar_path": career_path_trends_info['no_of_people_similar_path'],
                        "no_of_people_in_same_role": career_path_trends_info['no_of_people_in_same_role'],
                        "skills": skills,
                        "current_role": career_path_trends_info['current_role']
                    }
                }
                self.logger.log_metrics(logging_payload)
                return True
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return 'Unauthorized'
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return 'Bad Request'
        else:
            return False

    def delete_bookmark_career_path(self, career_path_id, headers):
        """method for bookmark_career_path"""
        result = self.requests.delete(
            '{}/bookmark_career/{}'.format(str(self.platform_url), career_path_id),
            headers={**self.headers, **headers})
        if result.status_code == Status.HTTP_200_OK:
            return_result = result.json()
            if return_result['response'] == 'success':
                career_path_trends_info = return_result['result']
                skills = [i['skill_name'] for i in career_path_trends_info['skills']['results']]
                logging_payload = {
                    'client_id': self.client_id,
                    'app_id': self.app_id,
                    'product_id': self.product_id,
                    'log_type': 'api_transaction',
                    'storage': 'ds',
                    'data': {
                        "candidate_id": career_path_trends_info['candidate_id'],
                        "endpoint": "unbookmark_career_paths",
                        "role_id": career_path_trends_info['role_id'],
                        "role_name": career_path_trends_info['role_name'],
                        "no_of_jobs": career_path_trends_info['no_of_jobs']['results'],
                        "no_of_people_similar_path": career_path_trends_info['no_of_people_similar_path'],
                        "no_of_people_in_same_role": career_path_trends_info['no_of_people_in_same_role'],
                        "skills": skills,
                        "current_role": career_path_trends_info['current_role']
                    }
                }
                self.logger.log_metrics(logging_payload)
                return {'response': True, 'message': return_result['message']}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': result.json()['message'], 'code': result.status_code}
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Unauthorized', 'code': result.status_code}
        else:
            return {'response': False, 'message': result.json()['message'], 'code': result.status_code}
