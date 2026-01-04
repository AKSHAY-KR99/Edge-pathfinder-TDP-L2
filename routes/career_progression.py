"""career_progression module"""
import requests
from flask import request
from flask_restful import Resource
from marshmallow import ValidationError

from controllers.career_progression.career_path_recommendation_controller import \
    CareerPathRecommendationsController
from controllers.career_progression.express_interest_in_role_controller import \
    ExpressInterestRoleController
from controllers.career_progression.fetch_jobs_on_role_controller import \
    FetchJobsOnRoleController
from controllers.career_progression.fetch_role_details_controller import \
    RoleDetailsController
from controllers.career_progression.role_to_skill_recommendation_controller import \
    RoleToSkillRecommendationsController
from controllers.career_progression.bookmark_career_path_controller import \
    BookmarkCareerPathController
from controllers.career_progression.create_career_path_controller import \
    CreateCareerPathController
from controllers.career_progression.fetch_bookmarked_career_paths_controller import \
    FetchBookmarkedCareerPathsController
from controllers.career_progression.fetch_completed_course_controller import \
    FetchCompletedCourseController
from controllers.career_progression.fetch_role_specialization_controller import \
    FetchRoleSpecializationController
from controllers.career_progression.interested_career_path_controller import \
    InterestedCareerPathController
from controllers.career_progression.career_stats_controller import \
    CareerStatsController
from controllers.career_progression.revoke_interested_career_path import \
    RevokeInterestRoleController
from controllers.career_progression.fetch_courses_controller import \
    FetchCoursesController
from controllers.career_progression.add_interested_courses_controller import \
    AddInterestedCoursesController
from controllers.career_progression.mark_course_complete_controller import \
    MarkCourseCompleteController
from controllers.career_progression.course_skills_controller import CourseSkillsController
from exceptions.pathfinder_exception import PathfinderException, CustomException, PathfinderUnauthorizedException
from services.schema_validations import career_progression_validations
from utils.app_response import get_response
from utils.status import Status


class CareerPathRecommendations(Resource):
    """This is a class for career path recommendations."""

    def get(self, candidate_id):
        """GET method for job_recommendations"""
        career_path_recommendation = CareerPathRecommendationsController()
        results = career_path_recommendation.get_career_path_recommendation(candidate_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        if results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class RoleDetails(Resource):
    """This is a class for candidate role details."""

    def get(self, role_id):
        """GET method for job_recommendation"""
        role_details = RoleDetailsController()
        results = role_details.get_role_details(role_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class RoleToSkillRecommendations(Resource):
    """This is a class for candidate role to skill recommendations."""

    def get(self, role_name, candidate_id):
        """GET method for job_recommendation"""
        role_to_skill_recommendations = RoleToSkillRecommendationsController()
        results = role_to_skill_recommendations.get_role_to_skill_recommendations(
            role_name,
            candidate_id,
            request.headers
        )
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED

    def post(self):
        try:
            schema = career_progression_validations.RoleToSkillRecommendationsSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        role_to_skill_recommendations = RoleToSkillRecommendationsController()
        results = role_to_skill_recommendations.add_title_to_skill(payload, request.headers)
        if results['response']:
            return results, Status.HTTP_201_CREATED
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        elif results['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return results, Status.HTTP_400_BAD_REQUEST
        return results, Status.HTTP_202_ACCEPTED


class FetchJobsOnRole(Resource):
    """This  is a class for fetch job on role."""

    def get(self, role_id, candidate_id):
        """GET method for skill_trending"""
        fetch_jobs_on_role = FetchJobsOnRoleController()
        results = fetch_jobs_on_role.get_jobs_on_role(role_id, candidate_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class ExpressInterestRole(Resource):
    """This is a class for candidate express interest role."""

    def post(self):
        """POST method for express_interest_role"""
        try:
            schema = career_progression_validations.ExpressInterestRoleSchema()
            payload = schema.load(request.get_json())
            express_interest_role = ExpressInterestRoleController()
            results = express_interest_role.express_interest_role(payload, request.headers)
            if results['response']:
                return results, Status.HTTP_201_CREATED
            elif not results['response']:
                if results['status_code'] == Status.HTTP_400_BAD_REQUEST:
                    return results, Status.HTTP_400_BAD_REQUEST
                elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
                    return results, Status.HTTP_401_UNAUTHORIZED
                return results, Status.HTTP_202_ACCEPTED
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        except requests.exceptions.ConnectionError as ex:
            message = str(ex.args) if ex.args else 'Connection Error'
            return {'response': False, 'message': 'Connection Error', 'status_code': 5000}, \
                Status.HTTP_500_INTERNAL_SERVER_ERROR
        except Exception as ex:
            message = str(ex.args) if ex.args else 'failure'
            return {'response': False, 'message': message, 'status_code': 5000}, \
                Status.HTTP_500_INTERNAL_SERVER_ERROR


class FetchRoleSpecializations(Resource):
    """This is a class for fetch role specialization."""

    def get(self, candidate_id, role_name):
        """GET method for fetch_role_specializations"""
        fetch_role_specializations = FetchRoleSpecializationController()
        results = fetch_role_specializations.get_role_specialization(candidate_id, role_name, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class InterestedCareerPath(Resource):
    """This is a class for interested career path."""

    def get(self, candidate_id):
        """GET method for interested_career_path"""
        interested_career_path = InterestedCareerPathController()
        results = interested_career_path.get_interested_career_path(candidate_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class BookmarkCareerPath(Resource):
    """This is a class for bookmark career path."""

    def post(self):
        """POST method for bookmark_career_path"""
        try:
            schema = career_progression_validations.BookmarkCareerPathSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        bookmark_career_path = BookmarkCareerPathController()
        results = bookmark_career_path.bookmark_career_path(payload, request.headers)
        if results is True:
            return {'response': True}, Status.HTTP_201_CREATED
        elif results == 'Unauthorized':
            return {'response': False, 'message': 'Session has expired'}, Status.HTTP_401_UNAUTHORIZED
        elif results == 'Bad Request':
            return {'response': False, 'message': 'Bad Request'}, Status.HTTP_400_BAD_REQUEST
        return {'response': False}, Status.HTTP_202_ACCEPTED

    def delete(self, *args, **kwargs):
        """Delete bookmark_career_path"""
        if kwargs.get('career_path_id', False) is not False:
            career_path_id = kwargs['career_path_id']
            bookmark_career_path = BookmarkCareerPathController()
            results = bookmark_career_path.delete_bookmark_career_path(career_path_id, request.headers)
            if results['response']:
                return {'response': True, 'message': results['message']}, Status.HTTP_200_OK
            elif results['code'] == Status.HTTP_400_BAD_REQUEST:
                return {'response': False, 'message': results['message']}, Status.HTTP_400_BAD_REQUEST
            elif results['code'] == Status.HTTP_401_UNAUTHORIZED:
                return {'response': False, 'message': 'Session has expired'}, Status.HTTP_401_UNAUTHORIZED
            return {'response': False}, Status.HTTP_202_ACCEPTED
        else:
            return {'response': False, 'message': 'Career path id is required'}, Status.HTTP_400_BAD_REQUEST
            

class FetchBookmarkedCareerPaths(Resource):
    """This is a class for fetch bookmarked career paths."""

    def get(self, candidate_id):
        """GET method for fetch_bookmarked_career_paths"""
        bookmarked_career_path = FetchBookmarkedCareerPathsController()
        results = bookmarked_career_path.get_bookmarked_career_path(candidate_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class CreateCareerPath(Resource):
    """"This is a class for Create career path."""

    def post(self):
        """POST method for create_career_path"""
        try:
            schema = career_progression_validations.CreateCareerPathSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        career_path = CreateCareerPathController()
        results = career_path.create_career_path(payload, request.headers)
        if results['response']:
            return results, Status.HTTP_201_CREATED
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        elif results['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return results, Status.HTTP_400_BAD_REQUEST
        return results, Status.HTTP_202_ACCEPTED


class FetchCompletedCourses(Resource):
    """This is a class for fetch completed courses."""

    def get(self, candidate_id):
        """GET method for fetch_completed_course"""
        try:
            fetch_completed_course = FetchCompletedCourseController()
            result = fetch_completed_course.get_completed_course(candidate_id, request.headers)
            return get_response(result), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR


class CareerStats(Resource):

    def get(self, candidate_id, role_id):
        career_stats = CareerStatsController()
        result = career_stats.get_career_stats(candidate_id, role_id, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class RevokeCareerPathInterest(Resource):

    def post(self):
        try:
            schema = career_progression_validations.RevokeCareerPathInterestSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        revoke_interest = RevokeInterestRoleController()
        result = revoke_interest.revoke_interest_role(payload, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class FetchCourses(Resource):

    def get(self, skill):
        if skill is None:
            return {'response': False, 'message': 'No Skill Provided'}, Status.HTTP_202_ACCEPTED
        fetch_courses = FetchCoursesController()
        result = fetch_courses.fetch_courses_by_skill(skill, request.headers)
        if not result['response']:
            return result, Status.HTTP_202_ACCEPTED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_200_OK

    def post(self):
        fetch_courses = FetchCoursesController()
        result = fetch_courses.fetch_courses_by_skills(request.get_json(), request.headers)
        if not result['response']:
            return result, Status.HTTP_202_ACCEPTED
        if result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_201_CREATED


class AddInterestedCourses(Resource):

    def post(self):
        try:
            schema = career_progression_validations.AddInterestedCoursesSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        add_interested = AddInterestedCoursesController()
        result = add_interested.add_interested_courses(payload, request.headers)
        if result is True:
            return {'response': True}, Status.HTTP_201_CREATED
        elif result == 'Unauthorized':
            return {'response': False, 'message': 'Session has expired'}, Status.HTTP_401_UNAUTHORIZED
        elif result == 'Bad Request':
            return {'response': False, 'message': 'Bad Request'}, Status.HTTP_400_BAD_REQUEST
        return {'response': False, 'message': 'Unable to add Interested Courses'}, Status.HTTP_202_ACCEPTED


class MarkCompletedCourses(Resource):

    def put(self):
        try:
            schema = career_progression_validations.MarkCompletedCoursesSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        mark_completed = MarkCourseCompleteController()
        result = mark_completed.mark_course_complete(payload, request.headers)
        if result is True:
            return {'response': True}, Status.HTTP_201_CREATED
        elif result == 'Unauthorized':
            return {'response': False, 'message': 'Session has expired'}, Status.HTTP_401_UNAUTHORIZED
        elif result == 'Bad Request':
            return {'response': False, 'message': 'Bad Request'}, Status.HTTP_400_BAD_REQUEST
        return {'response': False, 'message': 'Unable to Mark Courses'}, Status.HTTP_202_ACCEPTED


class CourseSkills(Resource):

    def post(self):
        try:
            schema = career_progression_validations.CourseSkillsSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        course_skills = CourseSkillsController()
        result = course_skills.add_course_skill(payload, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED

    def delete(self, candidate_id, course_id, skill):
        course_skills = CourseSkillsController()
        payload = {
            'candidate_id': candidate_id,
            'course_id': course_id,
            'skill': skill
        }
        result = course_skills.delete_course_skill(payload, request.headers)
        if result is True:
            return {'response': True}, Status.HTTP_200_OK
        elif result == 'Unauthorized':
            return {'response': False, 'message': 'Session has expired'}, Status.HTTP_401_UNAUTHORIZED
        return {'response': False, 'message': 'Unable to Delete Course Skills'}, Status.HTTP_202_ACCEPTED
