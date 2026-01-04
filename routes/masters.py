"""masters module"""

from flask import request,Response, make_response
from flask_restful import Resource
from marshmallow import ValidationError

from controllers.masters.master_controller import MasterController
from controllers.masters.data_sharing_controller import DataSharingController
from controllers.masters.SkillTrendingController import SkillTrendingController
from controllers.masters.role_to_title_controller import RoleToTitleController
from controllers.masters.resume_download_controller import ResumeDownloadController
from app import configs
from utils.status import Status
from utils.decorators import url_quote

class AccountSuggestions(Resource):
    """This is a class for account suggestions"""

    def get(self, search_string):
        """GET method for account_suggestions"""
        account_suggestion = MasterController()
        auto_suggest_from_l1 = configs. \
            get_config_data('l1_auto_suggestion_apis').get('account')
        result = account_suggestion. \
            get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class DepartmentSuggestions(Resource):
    """This is a class for department suggestions."""

    def get(self, search_string):
        """GET method for department_suggestions"""
        department_suggestion = MasterController()
        auto_suggest_from_l1 = configs. \
            get_config_data('l1_auto_suggestion_apis').get('department')
        result = department_suggestion. \
            get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class FunctionSuggestions(Resource):
    """This is a class for function suggestion."""

    def get(self, search_string):
        """GET method for function_suggestions"""
        function_suggestion = MasterController()
        auto_suggest_from_l1 = configs. \
            get_config_data('l1_auto_suggestion_apis').get('function')
        result = function_suggestion. \
            get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class GradeSuggestions(Resource):
    """This is a class for grade_suggestions."""

    def get(self, search_string):
        """GET method for grade_suggestions"""
        grade_suggestion = MasterController()
        auto_suggest_from_l1 = configs. \
            get_config_data('l1_auto_suggestion_apis').get('grade')
        result = grade_suggestion. \
            get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class SubGradeSuggestions(Resource):
    """This is a class for sub_grade_suggestions."""

    def get(self, search_string):
        """GET method for sub_grade_suggestions"""
        sub_grade_suggestion = MasterController()
        auto_suggest_from_l1 = configs. \
            get_config_data('l1_auto_suggestion_apis').get('sub_grade')
        result = sub_grade_suggestion. \
            get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class LocationSuggestions(Resource):
    """This is a class for location suggestions."""

    def get(self, search_string):
        """GET method for location_suggestions"""
        location_suggestion = MasterController()
        auto_suggest_from_l1 = configs. \
            get_config_data('l1_auto_suggestion_apis').get('location')
        result = location_suggestion. \
            get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class RoleSuggestions(Resource):
    """This is a class for role suggestions."""

    def get(self, search_string):
        """GET method for role suggestions"""
        role_suggestion = MasterController()
        auto_suggest_from_l1 = configs. \
            get_config_data('l1_auto_suggestion_apis').get('role')
        result = role_suggestion. \
            get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class SkillSuggestions(Resource):
    """This is a class for skill suggestions."""
    @url_quote(['search_string'])
    def get(self, search_string):
        """GET method for skill_suggestions"""
        skill_suggestion = MasterController()
        auto_suggest_from_l1 = configs. \
            get_config_data('l1_auto_suggestion_apis').get('skill')
        result = skill_suggestion. \
            get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class TitleSuggestions(Resource):
    """This is a class for title suggestions."""

    def get(self, search_string):
        """GET method for title_suggestions"""
        title_suggestion = MasterController()
        auto_suggest_from_l1 = configs.get_config_data('l1_auto_suggestion_apis').get('title')
        result = title_suggestion.get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class DomainSuggestions(Resource):
    """This is a class for domain suggestions."""

    def get(self, search_string):
        """GEt method for domain_suggestions."""
        domain_suggestion = MasterController()
        auto_suggest_from_l1 = configs. \
            get_config_data('l1_auto_suggestion_apis').get('domain')
        result = domain_suggestion. \
            get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class CompanySuggestions(Resource):
    """This is a class for company suggestions."""

    def get(self, search_string):
        """GET method for company_suggestions"""
        company_suggestion = MasterController()
        auto_suggest_from_l1 = configs. \
            get_config_data('l1_auto_suggestion_apis').get('company')
        result = company_suggestion. \
            get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class InstituteSuggestions(Resource):
    """This is a class for institute suggestions."""

    def get(self, search_string):
        """GET method for institute suggestions."""
        institute_suggestion = MasterController()
        auto_suggest_from_l1 = configs. \
            get_config_data('l1_auto_suggestion_apis').get('institute')
        result = institute_suggestion. \
            get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED

class SkillTrending(Resource):
    @url_quote(['skill'])
    def get(self, skill):
        skill_trend = SkillTrendingController()
        result = skill_trend.get_skill_trending(skill, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class ManagerSuggestions(Resource):

    def get(self, search_string):

        manager_suggestion = MasterController()
        auto_suggest_from_l1 = configs.get_config_data('l1_auto_suggestion_apis').get('managers')
        result = manager_suggestion.get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class JobFamilySuggestions(Resource):

    def get(self, search_string):
        manager_suggestion = MasterController()
        auto_suggest_from_l1 = configs.get_config_data('l1_auto_suggestion_apis').get('job_family')
        result = manager_suggestion.get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class ResumeDownload(Resource):

    def get(self, candidate_id):

        resume_download = ResumeDownloadController()
        result = resume_download.download_resume(candidate_id, request.headers)
        if result['response']:
            response = make_response(result, 200)
            response.headers['Content-Disposition']= 'attachment;filename="{}"'.format(result['resume_uploaded_name'])
            return response
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class AddMembers(Resource):
    """This is a class for add_members"""

    def get(self, search_string):
        """GET method for add_members"""
        account_suggestion = MasterController()
        auto_suggest_from_l1 = configs. \
            get_config_data('l1_auto_suggestion_apis').get('add_members')
        result = account_suggestion. \
            get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        result['response'] = True
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class CountrySuggestions(Resource):
    """This is a class for Country Suggestions"""

    def get(self, search_string):
        """GET method for auto_country_suggestions"""
        account_suggestion = MasterController()
        auto_suggest_from_l1 = configs.get_config_data('l1_auto_suggestion_apis').get('country')
        result = account_suggestion.get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class CertificateSuggestions(Resource):
    """This is a class for Certificate Suggestions"""

    def get(self, search_string):
        """GET method for auto_certificate_suggestions"""
        account_suggestion = MasterController()
        auto_suggest_from_l1 = configs.get_config_data('l1_auto_suggestion_apis').get('certificate_master')
        result = account_suggestion.get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class VisaSuggestions(Resource):
    """This is a class for Visa Suggestions"""

    def get(self, search_string):
        """GET method for auto_visa_suggestions"""
        account_suggestion = MasterController()
        auto_suggest_from_l1 = configs.get_config_data('l1_auto_suggestion_apis').get('visa')
        result = account_suggestion.get_all_master_controller_api(auto_suggest_from_l1, search_string, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class RoleToTitleRecommendations(Resource):

    def get(self, role):
        role_to_title = RoleToTitleController()
        result = role_to_title.fetch_role_to_title_recommendations(role, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class ProjectAutoSuggestions(Resource):

    def get(self, project):
        project_suggestions = MasterController()
        auto_suggest_from_l1 = configs.get_config_data('l1_auto_suggestion_apis').get('project')
        result = project_suggestions.get_all_master_controller_api(auto_suggest_from_l1,project, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class DataSharingResource(Resource):
    """
    API for retrieving data through hasura graphql service
    """
    def post(self, *args, **kwargs):
        try:
            payload = request.get_json()
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        data_sharing_controller = DataSharingController()
        table_name = kwargs.get('table_name', None)
        result = data_sharing_controller.get_data_through_graphql(request.headers, table_name, payload)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_202_ACCEPTED:
            return result, Status.HTTP_202_ACCEPTED
        return result, Status.HTTP_202_ACCEPTED
