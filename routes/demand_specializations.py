"""demand_specialization module"""

from flask import request
from flask_restful import Resource
from marshmallow import ValidationError, EXCLUDE, INCLUDE

from controllers.demand_specializations.specialization_recommendation_controller \
    import SpecializationRecommendationController
from controllers.demand_specializations.specialization_feedback_controller \
    import SpecializationFeedbackController
from controllers.demand_specializations.add_interested_specialization_controller \
    import AddInterestedSpecializationController
from controllers.demand_specializations.fetch_interested_specialization \
    import FetchInterestedSpecializationController
from controllers.demand_specializations.fetch_profile_specialization \
    import FetchProfileSpecializationController
from controllers.demand_specializations.create_specialization_controller \
    import CreateSpecializationController
from controllers.demand_specializations.AddInterestSkillController import AddInterestInSkillController
from controllers.demand_specializations.FetchCurrentStatusController import FetchCurrentStatusController
from controllers.demand_specializations.FetchInterestedSkillsController import FetchInterestedSkillsController
from controllers.demand_specializations.FetchProgressCoursesController import FetchInProgressCoursesController
from controllers.demand_specializations.FetchRecommendedSkillsController import FetchRecommendedSkillsController
from controllers.demand_specializations.RevokeInterestSkillController import RevokeInterestInSkillController
from controllers.demand_specializations.RevokeInterestSpecializationController \
    import RevokeInterestSpecializationController
from controllers.demand_specializations.SkillFeedbackController import SkillFeedbackController
from exceptions.pathfinder_exception import PathfinderException, CustomException, PathfinderUnauthorizedException
from services.schema_validations import demand_specializations_validations
from utils.app_response import get_response
from utils.status import Status


class SpecializationRecommendation(Resource):
    """This is a class for specialization recommendation."""

    def get(self, candidate_id):
        """GET method for specialization_recommendation"""
        special_recommendation = SpecializationRecommendationController()
        results = special_recommendation.get_special_recommendation(candidate_id, request.headers)
        if not results['response']:
            if results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
                return results, Status.HTTP_401_UNAUTHORIZED
            return results, Status.HTTP_202_ACCEPTED
        return results, Status.HTTP_200_OK


class SpecializationFeedback(Resource):
    """This is a class for specialization feedback."""

    def post(self):
        """POST method for specialization_feedback"""
        try:
            schema = demand_specializations_validations.SpecializationFeedbackSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        special_feedback = SpecializationFeedbackController()
        result = special_feedback.specialization_feedback(payload, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class AddInterestedSpecialization(Resource):
    """This is a class for add interested specialization."""

    def post(self):
        """POST method for add_interested_specialization """
        try:
            schema = demand_specializations_validations.AddInterestedSpecializationSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        add_interest = AddInterestedSpecializationController()
        result = add_interest.add_interested_specialization(payload, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class FetchInterestedSpecialization(Resource):
    """This is a class for fetch interested specialization"""

    def get(self, candidate_id):
        """GET method for fetch_interested_specialization"""
        fetch_interest = FetchInterestedSpecializationController()
        results = fetch_interest.fetch_interested_specialization(candidate_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class FetchProfileSpecialization(Resource):
    """This is a class for fetch profile specialization"""

    def get(self, candidate_id):
        """GET meethod for fetch_profile_specialization"""
        fetch_profile = FetchProfileSpecializationController()
        results = fetch_profile.fetch_profile_specialization(candidate_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class CreateSpecialization(Resource):
    """This is a class for create specialization."""

    def post(self):
        """POST method for create_specialization"""
        try:
            schema = demand_specializations_validations.CreateSpecializationSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        create_special = CreateSpecializationController()
        result = create_special.create_specialization(payload, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class FetchRecommendedSkills(Resource):

    def get(self, candidate_id: str):
        recommend_skills = FetchRecommendedSkillsController()
        result = recommend_skills.fetch_recommended_skills(candidate_id, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class AddInterestInSkill(Resource):

    def post(self):
        try:
            schema = demand_specializations_validations.AddInterestInSkillSchema()
            payload = schema.load(request.get_json(), unknown=EXCLUDE)
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        interest_skill = AddInterestInSkillController()
        result = interest_skill.add_interest_in_skill(payload, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class SkillFeedback(Resource):

    def post(self):
        try:
            schema = demand_specializations_validations.SkillFeedbackSchema()
            payload = schema.load(request.get_json(), unknown=EXCLUDE)
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        skill_feedback = SkillFeedbackController()
        result = skill_feedback.skill_feedback_report(payload, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class FetchInterestedSkills(Resource):

    def get(self, candidate_id: str):
        fetch_interested_skills = FetchInterestedSkillsController()
        result = fetch_interested_skills.fetch_interested_in_skills(candidate_id, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class RevokeInterestSpecialization(Resource):

    def post(self):
        try:
            schema = demand_specializations_validations.RevokeInterestSpecializationSchema()
            payload = schema.load(request.get_json(), unknown=EXCLUDE)
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        revoke_specialization = RevokeInterestSpecializationController()
        result = revoke_specialization.revoke_interest_in_specialization(payload, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class RevokeInterestInSkill(Resource):

    def post(self):
        try:
            schema = demand_specializations_validations.RevokeInterestInSkillSchema()
            payload = schema.load(request.get_json(), unknown=EXCLUDE)
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        revoke_skill = RevokeInterestInSkillController()
        result = revoke_skill.revoke_interest_in_skill(payload, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class FetchCurrentStatus(Resource):

    def get(self, candidate_id: str):
        try:
            current_status = FetchCurrentStatusController()
            result = current_status.fetch_current_status(candidate_id, request.headers)
            return get_response(result), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR


class FetchInProgressCourses(Resource):

    def get(self, candidate_id: str):
        try:
            in_progress_courses = FetchInProgressCoursesController()
            result = in_progress_courses.fetch_in_progress_courses(candidate_id, request.headers)
            return get_response(result), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR
