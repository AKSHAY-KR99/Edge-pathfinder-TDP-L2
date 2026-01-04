"""fetch_completed_course_controller module"""
from exceptions.pathfinder_error import ErrorMessage, ErrorCode
from exceptions.pathfinder_exception import PathfinderUnauthorizedException, CustomException
from utils.status import Status


class FetchCompletedCourseController:
    """
    This is a class for fetch completed course.
    """

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_completed_course(self, candidate_id, headers):
        """ Returns completed_course"""
        response = self.requests.get('{}/fetch_completed_courses/{}'.format(
            str(self.platform_url), candidate_id), headers=headers, allow_redirects=True
        )
        if response.status_code == Status.HTTP_200_OK:
            return response.json()['results']
        elif response.status_code == Status.HTTP_401_UNAUTHORIZED:
            raise PathfinderUnauthorizedException(ErrorMessage.SESSION_EXPIRED, ErrorCode.SESSION_EXPIRED)

        error = response.json()
        raise CustomException(error['message'], error['code'])
