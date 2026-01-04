"""job_feedback_controller module"""

import json

from utils.status import Status


class JobFeedbackController:
    """This is a class for job feedback."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def feedback_on_recommended_job(self, payload, headers):
        """returns feedback_on_recommend_job"""
        rank_info = payload.get('rank_info', None)
        query = payload.get('query', None)
        type = payload.get('type', None)
        feedback_info = payload.get('feedback_info', None)
        feedback_type = payload.get('feedback_type', None)

        try:
            del payload['rank_info']
        except KeyError:
            pass
        try:
            del payload['query']
        except KeyError:
            pass

        try:
            del payload['feedback_info']
        except KeyError:
            pass

        try:
            del payload['type']
        except KeyError:
            pass

        try:
            del payload['feedback_type']
        except KeyError:
            pass

        result = self.requests. \
            post('{}/job_feedback'.format(str(self.platform_url)), data=json.dumps(payload),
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
                        'job_id': payload['job_id'],
                        'endpoint': 'job_feedback',
                        'rank_info': rank_info,
                        'query': query,
                        'type': type,
                        'feedback_info': feedback_info,
                        'event': ('Jobs: {}'.format(feedback_type))
                    }
                }
                self.logger.log_metrics(logging_payload)
                return {'response': True}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            response = result.json()
            return {'response': False, 'message': response['message'], 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        else:
            return {'response': False, 'message': 'Unable add Job Feedback', 'status_code': result.status_code}
