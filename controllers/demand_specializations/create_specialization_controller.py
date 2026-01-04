"""create_specialization_controller module"""

import json

from utils.status import Status


class CreateSpecializationController:
    """This is a class for create specialization."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def create_specialization(self, payload, headers):
        """method for create_specialization"""
        rank_info = payload.get('rank_info', None)
        feedback_info = payload.get('feedback_info', None)
        Specialisation_mandatory_flag = payload.get('Specialisation_mandatory_flag', None)

        try:
            del payload['rank_info']
        except KeyError:
            pass
        try:
            del payload['feedback_info']
        except KeyError:
            pass

        try:
            del payload['Specialisation_mandatory_flag']
        except KeyError:
            pass

        result = self.requests.post\
            ('{}/specialization'.format(str(self.platform_url)), data=json.dumps(payload),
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
                        'endpoint': 'create_specialization',
                        'id': payload['id'],
                        'specialization_name': payload['specialization_name'],
                        'specialization_reason': payload['specialization_reason'],
                        'specialization_interest': payload['specialization_interest'],
                        'specialization_skills': payload['specialization_skills'],
                        'active': payload['active'],
                        'rank_info': rank_info,
                        'feedback_info': feedback_info,
                        'Specialisation_mandatory_flag': Specialisation_mandatory_flag
                    }
                }
                self.logger.log_metrics(logging_payload)
                return {'response': True, 'data': return_result['results']}
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        else:
            return_result = result.json()
            return {
                'response': False,
                'message': return_result['message'],
                'status_code': result.status_code
            }
