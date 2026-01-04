import json

from utils.status import Status


class AddInterestInSkillController:

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def add_interest_in_skill(self, payload, headers):
        rank_info = payload.get('rank_info', None)
        feedback_info = payload.get('feedback_info', None)

        try:
            del payload['rank_info']
        except KeyError:
            pass

        try:
            del payload['feedback_info']
        except KeyError:
            pass

        result = self.requests.post('{}/add_interested_skills'.format(str(self.platform_url)), data=json.dumps(payload),
                                    headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            return_result = result.json()
            if return_result['response'] == 'success':
                logging_payload = {
                    'client_id': self.client_id,
                    'app_id': self.app_id,
                    'product_id': self.product_id,
                    'log_type': 'api_transaction',
                    'storage': 'ds',
                    'data': {
                        'candidate_id': payload['candidate_id'],
                        'endpoint': 'add_interested_skill',
                        'skill_name': payload['skill_name'],
                        'rank_info': rank_info,
                        'feedback_info': feedback_info
                    }
                }
                self.logger.log_metrics(logging_payload)
                return {'response': True, 'data': return_result['result']}
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        else:
            return {
                'response': False,
                'message': 'Unable to update interest in Skill',
                'status_code': result.status_code
            }
