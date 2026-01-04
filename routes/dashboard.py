import urllib

from flask import request
from flask_restful import Resource
from controllers.dashboard.DashboardController import DashboardController
from utils.status import Status
from exceptions.pathfinder_exception import PathfinderException, CustomException, PathfinderUnauthorizedException
from utils.app_response import get_response


class Dashboard(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        profile_analysis = dashboard_controller.fetch_profile_analysis(request.headers, query_params)
        profile_strength_distribution = dashboard_controller.fetch_profile_strength(request.headers, query_params)
        organisation_preferences = dashboard_controller.fetch_organisation_preferences(request.headers, query_params)
        trending_skills = dashboard_controller.fetch_trending_skills(request.headers, query_params)
        in_demand_specializations = dashboard_controller.fetch_indemand_skill_specializations(request.headers, query_params)
        candidate_skills_specialization_lists = dashboard_controller.fetch_candidate_skills_specialization_lists(
            request.headers, query_params)
        smart_jobs = dashboard_controller.fetch_smart_jobs(request.headers, query_params)
        career_pathways = dashboard_controller.fetch_career_pathways(request.headers, query_params)
        selected_career_path = dashboard_controller.fetch_selected_career_path(request.headers, query_params)
        new_career_path = dashboard_controller.fetch_new_career_path(request.headers, query_params)
        results = {
            "profile_analysis": profile_analysis,
            "profile_strength_distribution": profile_strength_distribution,
            "organisation_preferences": organisation_preferences,
            "trending_skills": trending_skills.get('top_trending_skills') or trending_skills,
            "de_trending_skills": trending_skills.get('top_de_trending_skills') or trending_skills,
            "in_demand_skills_specializations": in_demand_specializations,
            "candidate_skills_specialization_lists": candidate_skills_specialization_lists,
            "smart_jobs": smart_jobs,
            "career_pathways": career_pathways,
            "selected_career_path": selected_career_path,
            "new_career_path": new_career_path
        }
        return results, Status.HTTP_200_OK


class ProfileAnalysisCandidateList(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        profile_analysis_candidates = dashboard_controller.fetch_profile_analysis(request.headers, query_params)
        return profile_analysis_candidates, Status.HTTP_200_OK


class ProfileStrengthCandidateList(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        profile_strength_candidates = dashboard_controller.fetch_profile_strength(request.headers, query_params)
        return profile_strength_candidates, Status.HTTP_200_OK


class OrganisationalPreferenceCandidateList(Resource):

    def get(self, entity,preference_name):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        organisational_preference_candidates = dashboard_controller.fetch_organisational_preference_candidates(
            request.headers, query_params, entity, preference_name
        )
        return organisational_preference_candidates, Status.HTTP_200_OK


class TopTrendingCandidatesList(Resource):

    def get(self, skill_name):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        trending_skill_candidates = dashboard_controller.fetch_trending_skills_candidates(
             skill_name, request.headers, query_params
        )
        return trending_skill_candidates, Status.HTTP_200_OK

class InDemandCandidateList(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        in_demand_skills_candidates = dashboard_controller.fetch_in_demand_skills_candidates(
            request.headers, query_params
        )
        return in_demand_skills_candidates, Status.HTTP_200_OK


class InterestedSpecializationCandidateList(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        interested_specialization_candidates = dashboard_controller.fetch_interested_specialization_candidates(
            request.headers, query_params
        )
        return interested_specialization_candidates, Status.HTTP_200_OK

class OrganisationalEntityPreferenceCandidateList(Resource):

    def get(self, entity):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        organisational_preference_candidates = dashboard_controller.fetch_organisational_entity_preference_candidates(
            request.headers, query_params, entity
        )
        return organisational_preference_candidates, Status.HTTP_200_OK

class InDemandskillsUserInterestDetailView(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        organisational_preference_candidates = dashboard_controller.fetch_in_demand_skills_user_interest_details(
            request.headers, query_params
        )
        return organisational_preference_candidates, Status.HTTP_200_OK

class NewSpecializations(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        organisational_preference_candidates = dashboard_controller.fetch_new_specializations(
            request.headers, query_params
        )
        return organisational_preference_candidates, Status.HTTP_200_OK

    def post(self):
        payload = request.get_json()
        if not payload and 'Content-Length' in request.headers:
            request.headers.pop('Content-Length')
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        organisational_preference_candidates = dashboard_controller.fetch_new_specializations(
            request.headers, query_params, payload
        )
        return organisational_preference_candidates, Status.HTTP_200_OK


class SelectedCareerPath(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        organisational_preference_candidates = dashboard_controller.fetch_selected_career_path_details(
            request.headers, query_params
        )
        return organisational_preference_candidates, Status.HTTP_200_OK

class ChoosenCareerPathDetails(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        organisational_preference_candidates = dashboard_controller.fetch_choosen_career_path_details(
            request.headers, query_params
        )
        return organisational_preference_candidates, Status.HTTP_200_OK

class SmartJobsDetails(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        organisational_preference_candidates = dashboard_controller.fetch_smart_jobs_details(
            request.headers, query_params
        )
        return organisational_preference_candidates, Status.HTTP_200_OK

class NewCareerPathDetails(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        organisational_preference_candidates = dashboard_controller.fetch_new_career_path_details(
            request.headers, query_params
        )
        return organisational_preference_candidates, Status.HTTP_200_OK

class SmartJobsAppliedDetails(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        applied_smart_jobs_candidates = dashboard_controller.fetch_smart_jobs_applied_details(
            request.headers, query_params
        )
        return applied_smart_jobs_candidates, Status.HTTP_200_OK

class TotalFilledSmartJobsDetails(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        total_filled_smart_jobs_candidates = dashboard_controller.fetch_total_filled_smart_jobs_details(
            request.headers, query_params
        )
        return total_filled_smart_jobs_candidates, Status.HTTP_200_OK

class TotalHotSmartJobsDetails(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        hot_smart_jobs_candidates = dashboard_controller.fetch_hot_smart_jobs_details(
            request.headers, query_params
        )
        return hot_smart_jobs_candidates, Status.HTTP_200_OK

class TopTrendingAndDetrendingSkills(Resource):

    def get(self):
        query_params = urllib.parse.urlencode(request.args.to_dict())
        dashboard_controller = DashboardController()
        top_trending_de_trending_skills_list = dashboard_controller.fetch_top_trending_de_trending_skills(
            request.headers, query_params
        )
        return top_trending_de_trending_skills_list, Status.HTTP_200_OK

#new dashboard summary view for each sections
class ProfileAnalysisSummayView(Resource):

    def get(self):
        try:
            query_params = urllib.parse.urlencode(request.args.to_dict())
            dashboard_controller = DashboardController()
            profile_analysis = dashboard_controller.fetch_profile_analysis(request.headers, query_params)
            return get_response(profile_analysis), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

class ProfileStrengthSummayView(Resource):

    def get(self):
        try:
            query_params = urllib.parse.urlencode(request.args.to_dict())
            dashboard_controller = DashboardController()
            results = dashboard_controller.fetch_profile_strength(request.headers, query_params)
            return get_response(results), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

class OrganizationalPreferenceSummayView(Resource):

    def get(self):
        try:
            query_params = urllib.parse.urlencode(request.args.to_dict())
            dashboard_controller = DashboardController()
            results = dashboard_controller.fetch_organisation_preferences(request.headers, query_params)
            return get_response(results), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

class TopTrendingSkillSummaryView(Resource):

    def get(self):
        try:
            query_params = urllib.parse.urlencode(request.args.to_dict())
            dashboard_controller = DashboardController()
            results = dashboard_controller.fetch_trending_skills(request.headers, query_params)
            return get_response(results), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

class InDemandSpecializationSummaryView(Resource):

    def get(self):
        try:
            query_params = urllib.parse.urlencode(request.args.to_dict())
            dashboard_controller = DashboardController()
            results = dashboard_controller.fetch_indemand_skill_specializations(request.headers, query_params)
            return get_response(results), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

class UserInterestedSpecializationSummaryView(Resource):

    def get(self):
        try:
            query_params = urllib.parse.urlencode(request.args.to_dict())
            dashboard_controller = DashboardController()
            results = dashboard_controller.fetch_candidate_skills_specialization_lists(request.headers, query_params)
            return get_response(results), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

class SmartJobsSummaryView(Resource):

    def get(self):
        try:
            query_params = urllib.parse.urlencode(request.args.to_dict())
            dashboard_controller = DashboardController()
            results = dashboard_controller.fetch_smart_jobs(request.headers, query_params)
            return get_response(results), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

class CareerPathwaySummaryView(Resource):

    def get(self):
        try:
            query_params = urllib.parse.urlencode(request.args.to_dict())
            dashboard_controller = DashboardController()
            results = dashboard_controller.fetch_career_pathways(request.headers, query_params)
            return get_response(results), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

class SelectedCareerPathSummaryView(Resource):

    def get(self):
        try:
            query_params = urllib.parse.urlencode(request.args.to_dict())
            dashboard_controller = DashboardController()
            results = dashboard_controller.fetch_selected_career_path(request.headers, query_params)
            return get_response(results), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR


class NewCareerPathSummaryView(Resource):

    def get(self):
        try:
            query_params = urllib.parse.urlencode(request.args.to_dict())
            dashboard_controller = DashboardController()
            results = dashboard_controller.fetch_new_career_path(request.headers, query_params)
            return get_response(results), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR
