from exceptions.pathfinder_error import ErrorMessage, ErrorCode
from exceptions.pathfinder_exception import PathfinderException, CustomException, PathfinderUnauthorizedException
from utils.status import Status


class FetchCurrentStatusController:

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def fetch_current_status(self, candidate_id: str, headers):
        response = self.requests.get('{}/fetch_candidate_current_status/{}'.format(
            str(self.platform_url), candidate_id), headers=headers, allow_redirects=True
        )
        if response.status_code == Status.HTTP_200_OK:
            return response.json()['results']
        elif response.status_code == Status.HTTP_401_UNAUTHORIZED:
            raise PathfinderUnauthorizedException(ErrorMessage.SESSION_EXPIRED, ErrorCode.SESSION_EXPIRED)

        error = response.json()
        raise CustomException(error['message'], error['code'])
