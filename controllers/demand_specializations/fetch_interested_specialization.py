"""fetch_interested_specialization module"""

from utils.status import Status


class FetchInterestedSpecializationController:
    """This is a class for fetch interested specialization."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def fetch_interested_specialization(self, candidate_id, headers):
        """returns fetch_interested_specialization"""
        results = self.requests.get\
            ('{}/fetch_interested_specializations/{}'.
             format(str(self.platform_url), candidate_id), headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_result = results.json()
            return return_result
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        return {'response': False, 'message': 'Unable to fetch Interested Specializations', 'status_code': results.status_code}
