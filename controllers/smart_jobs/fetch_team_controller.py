"""fetch_team_controller module"""

from utils.status import Status


class FetchTeamController:
    """This is a class for fetch a team controller"""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_team_details(self, job_id, headers):
        """method for get team_details"""
        results = self.requests.get\
            ('{}/fetch_team/{}'.format(str(self.platform_url), job_id), headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            del return_results['response']
            return_results['response'] = True
            return_results['team'] = return_results['results']
            del return_results['results']
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        else:
            return {'response': False, 'message': 'No Team Details Found', 'status_code': results.status_code}
