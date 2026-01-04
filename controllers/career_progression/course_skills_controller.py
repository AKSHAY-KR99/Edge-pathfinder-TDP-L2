import json

from utils.status import Status


class CourseSkillsController:

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']

    def add_course_skill(self, payload, headers):
        result = self.requests.post(
            '{}/course_skill'.format(str(self.platform_url)),
            data=json.dumps(payload), headers={**self.headers, **headers}, allow_redirects=True
        )
        if result.status_code == Status.HTTP_201_CREATED:
            return_result = result.json()
            if return_result['response'] == 'success':
                return {'response': True, 'message': return_result['message']}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': result.json()['message'], 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        else:
            return {
                'response': False,
                'message': result.json()['message'],
                'status_code': result.status_code
            }

    def delete_course_skill(self, payload, headers):
        result = self.requests.delete(
            '{}/course_skill'.format(str(self.platform_url)),
            data=json.dumps(payload), headers={**self.headers, **headers}, allow_redirects=True
        )
        if result.status_code == Status.HTTP_200_OK:
            return_result = result.json()
            if return_result['response']:
                return True
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return 'Unauthorized'
        else:
            return False
