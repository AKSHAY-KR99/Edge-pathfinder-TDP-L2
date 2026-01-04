"""express_interest_in_role_controller module"""

import json

from utils.status import Status


class ExpressInterestRoleController:
    """ Candidate can express his interest in role. """

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def express_interest_role(self, payload, headers):
        """method for express interest in role"""
        result = self.requests.post(
            '{}/express_interest_role'.format(str(self.platform_url)),
            data=json.dumps(payload),
            headers={**self.headers, **headers}
            , allow_redirects=True
        )

        if result.status_code == Status.HTTP_201_CREATED:
            response = result.json()
            if response['response'] == 'success':
                career_path_trends_info = response['result']
                skills = [i['skill_name'] for i in career_path_trends_info['skills']['results']]
                logging_payload = {
                    'client_id': self.client_id,
                    'app_id': self.app_id,
                    'product_id': self.product_id,
                    'log_type': 'api_transaction',
                    'storage': 'ds',
                    'data': {
                        'candidate_id': payload['candidate_id'],
                        'endpoint': 'express_interest_role',
                        'role_id': payload['role_id'],
                        "role_name": career_path_trends_info['role_name'],
                        "no_of_jobs": career_path_trends_info['no_of_jobs']['results'],
                        "no_of_people_similar_path": career_path_trends_info['no_of_people_similar_path'],
                        "no_of_people_in_same_role": career_path_trends_info['no_of_people_in_same_role'],
                        "skills": skills,
                        "current_role": career_path_trends_info['current_role']
                    }
                }
                self.logger.log_metrics(logging_payload)
                return {'response': True, 'result': response['result'], 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            response = result.json()
            return {'response': False, 'message': response['message'], 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        else:
            response = result.json()
            return {'response': False, 'message': response['message'], 'status_code': result.status_code}
