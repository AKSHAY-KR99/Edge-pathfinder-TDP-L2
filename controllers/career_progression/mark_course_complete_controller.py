import json

from utils.status import Status

class MarkCourseCompleteController:

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']

    def mark_course_complete(self, payload, headers):
        result = self.requests.put\
            ('{}/mark_course_complete'.format(str(self.platform_url)),
                                    data=json.dumps(payload), headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            return_result = result.json()
            if return_result['response']:
                return True
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return 'Unauthorized'
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return 'Bad Request'
        else:
            return False
