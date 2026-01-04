import json

from utils.status import Status


class FetchCoursesController:

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']

    def fetch_courses_by_skill(self, skill, headers):
        results = self.requests.get \
            ('{}/fetch_courses_by_skill/{}'.format(str(self.platform_url), skill), headers=headers, allow_redirects=True)
        return_results = results.json()
        if results.status_code == Status.HTTP_200_OK:
            del return_results['response']
            return_results['response'] = True
            return_results['status_code'] = results.status_code
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        return_results['status_code'] = results.status_code
        return return_results

    def fetch_courses_by_skills(self, skills, headers):
        results = self.requests.post \
            ('{}/fetch_courses_by_skills'.format(str(self.platform_url)), data=json.dumps(skills), headers={**self.headers, **headers}
             , allow_redirects=True)
        return_results = results.json()
        if results.status_code == Status.HTTP_200_OK:
            del return_results['response']
            return_results['response'] = True
            return_results['status_code'] = results.status_code
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': results.status_code}
        return_results['status_code'] = results.status_code
        return return_results
