"""smart_jobs module"""
from requests.exceptions import ConnectionError
from flask import request
from flask_restful import Resource
from marshmallow import ValidationError

from controllers.smart_jobs.job_recommendation_controller import JobRecommendationController
from controllers.smart_jobs.applied_jobs_controller import AppliedJobsController
from controllers.smart_jobs.bookmarks_controller import BookmarksController
from controllers.smart_jobs.job_summary_controller import JobSummaryController
from controllers.smart_jobs.job_description_controller import JobDescriptionController
from controllers.smart_jobs.project_details_controller import ProjectDetailsController
from controllers.smart_jobs.fetch_team_controller import FetchTeamController
from controllers.smart_jobs.skill_gap_controller import SkillGapController
from controllers.smart_jobs.job_certificate_controller import JobCertificateController
from controllers.smart_jobs.apply_job_controller import ApplyJobController
from controllers.smart_jobs.express_interest_controller import ExpressInterestController
from controllers.smart_jobs.job_feedback_controller import JobFeedbackController
from controllers.smart_jobs.apply_filters_controller import ApplyFiltersController
from controllers.smart_jobs.fetch_filters_controller import FetchFiltersController
from controllers.smart_jobs.job_search_controller import JobSearchController
from controllers.smart_jobs.line_manager_approval_controller import LineMangerApprovalController
from controllers.smart_jobs.job_card_info_controller import JobCardInfoController
from controllers.smart_jobs.candidate_metadata import CandidateMetaDataController
from controllers.smart_jobs.job_search_apply_filter_controller import JobSearchApplyFilterController
from services.schema_validations import smart_jobs_validations
from utils.status import Status
from app import app


class JobRecommendations(Resource):
    """This is a class for job recommendations."""

    def get(self, candidate_id, pg_no):
        """GET method for job_recommendation"""
        job_recommendations = JobRecommendationController()
        results = job_recommendations.get_job_recommendation(candidate_id, pg_no, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class AppliedJobs(Resource):
    """This is a class for applied jobs."""

    def get(self, candidate_id, job_id=None):
        """GET method for applied_jobs"""
        applied_jobs = AppliedJobsController()
        if candidate_id and job_id:
            results = applied_jobs.get_applied_job_status(candidate_id, job_id, request.headers)
        else:
            results = applied_jobs.get_applied_jobs(candidate_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class Bookmarks(Resource):
    """This is a class for bookmarks."""

    def get(self, candidate_id):
        """GET method for bookmarks"""
        bookmarks = BookmarksController()
        results = bookmarks.get_bookmarked_jobs(candidate_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED

    def post(self):
        """POST method for bookmarks"""
        try:
            schema = smart_jobs_validations.BookmarkSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        bookmarks = BookmarksController()
        results = bookmarks.add_bookmark(payload, request.headers)
        if results['response']:
            return results, Status.HTTP_201_CREATED
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        elif results['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return results, Status.HTTP_400_BAD_REQUEST
        return results, Status.HTTP_202_ACCEPTED


class UnBookmark(Resource):
    """This is a class for un-bookmarks."""

    def delete(self, bookmark_id):
        """Delete method for bookmarks"""
        bookmarks = BookmarksController()
        results = bookmarks.remove_bookmark(bookmark_id, request.headers)
        if results['response']:
            return results, Status.HTTP_201_CREATED
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class JobSummary(Resource):
    """This is a class for job summary."""

    def get(self, job_id):
        """GET method for job_summary"""
        job_summary = JobSummaryController()
        results = job_summary.get_job_summary(job_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class JobDescription(Resource):
    """This is a class for job description."""

    def get(self, job_id):
        """GET method for job_description"""
        job_description = JobDescriptionController()
        results = job_description.get_job_description(job_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class ProjectDetails(Resource):
    """This is a class for project details."""

    def get(self, job_id):
        """GET method for project_details"""
        project_details = ProjectDetailsController()
        results = project_details.get_project_details(job_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class FetchTeam(Resource):
    """This is a class for fetch team."""

    def get(self, job_id):
        """GET method for fetch_team"""
        fetch_team = FetchTeamController()
        results = fetch_team.get_team_details(job_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class SkillGap(Resource):
    """This is a class for skill gap."""

    def get(self, candidate_id, job_id):
        """GET method for skill_gap"""
        skill_gap = SkillGapController()
        results = skill_gap.get_skill_gap_analysis(candidate_id, job_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class JobCertificate(Resource):
    """This is a class for job certificate."""

    def get(self, job_id):
        """GET method for job_certificate"""
        job_certificate = JobCertificateController()
        results = job_certificate.get_job_certificate(job_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class ApplyJob(Resource):
    """This is a class for apply job."""

    def post(self):
        """POST method for apply_job"""
        try:
            apply_job = ApplyJobController()
            results = apply_job.apply_job(request.get_json(), request.headers)
            if results['response']:
                return results, Status.HTTP_201_CREATED
            elif not results['response']:
                if results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
                    return results, Status.HTTP_401_UNAUTHORIZED
                elif results['status_code'] == Status.HTTP_400_BAD_REQUEST:
                    return results, Status.HTTP_400_BAD_REQUEST
                return results, Status.HTTP_202_ACCEPTED
        except ConnectionError as ex:
            message = str(ex.args) if ex.args else 'Connection Error'
            return {'response': False, 'message': 'Connection Error', 'status_code': 5001}, 500
        except Exception as ex:
            message = str(ex.args) if ex.args else 'failure'
            return {'response': False, 'message': message, 'status_code': 5000}, 500

    def put(self):
        apply_job = ApplyJobController()
        results = apply_job.withdraw_job(request.get_json(), request.headers)
        if results['response']:
            return results, Status.HTTP_201_CREATED
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class ExpressInterest(Resource):
    """This is a class for express interest."""

    def post(self):
        """POST method for exp_interest"""
        try:
            schema = smart_jobs_validations.ExpressInterestSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        exp_interest = ExpressInterestController()
        results = exp_interest.express_interest_on_job(payload, request.headers)
        if results['response']:
            return results, Status.HTTP_201_CREATED
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        elif results['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return results, Status.HTTP_400_BAD_REQUEST
        return results, Status.HTTP_202_ACCEPTED


class JobFeedback(Resource):
    """This is a class for job feedback."""

    def post(self):
        """POST method for job_feedback"""
        try:
            schema = smart_jobs_validations.JobFeedbackSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        job_feedback = JobFeedbackController()
        results = job_feedback.feedback_on_recommended_job(payload, request.headers)
        if results['response']:
            return results, Status.HTTP_201_CREATED
        elif results['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return results, Status.HTTP_400_BAD_REQUEST
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class ApplyFilters(Resource):
    """This is a class for apply filters."""

    def post(self):
        """Post method for apply_filter"""
        try:
            schema = smart_jobs_validations.ApplyFiltersSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        apply_filter = ApplyFiltersController()
        results = apply_filter.apply_filters_on_recommendations(payload, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        elif results['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return results, Status.HTTP_400_BAD_REQUEST
        return results, Status.HTTP_202_ACCEPTED


class ResultFilters(Resource):

    def post(self):
        """This is a class for fetching filtered results."""
        try:
            result_suggestion = ApplyFiltersController()
            payload = request.get_json()
            result = result_suggestion.get_all_result_suggestion(request.headers, payload)
            if result['response']:
                return result, Status.HTTP_201_CREATED
            elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
                return result, Status.HTTP_401_UNAUTHORIZED
            elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
                return result, Status.HTTP_400_BAD_REQUEST
            return result, Status.HTTP_202_ACCEPTED
        except ConnectionError as ex:
            message = str(ex.args) if ex.args else 'Connection Error'
            return {'response': False, 'message': 'Connection Error', 'status_code': 5001}, 500
        except Exception as ex:
            message = str(ex.args) if ex.args else 'failure'
            return {'response': False, 'message': message, 'status_code': 5000}, 500


class FetchFilter(Resource):
    """This is a class for fetch filter."""

    def get(self, candidate_id, app_id):
        """GET method for fetch_filter"""
        fetch_filters = FetchFiltersController()
        results = fetch_filters.fetch_filters_for_display(candidate_id, app_id, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        elif results['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return results, Status.HTTP_400_BAD_REQUEST
        return results, Status.HTTP_202_ACCEPTED


class JobSearch(Resource):
    """This is a class for job search."""

    def post(self):
        """POST method for job search"""
        try:
            schema = smart_jobs_validations.JobSearchSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        job_search = JobSearchController()
        results = job_search.search_for_jobs(payload, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        elif results['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return results, Status.HTTP_400_BAD_REQUEST
        return results, Status.HTTP_202_ACCEPTED


class LineManagerApproval(Resource):
    """This is a class for line manager approval."""

    def post(self):
        """GET method for line manager approval."""
        line_manager_approval_response = LineMangerApprovalController()
        payload, headers = request.get_json(), request.headers
        self.tenant_access_control = app.config['TENANT_ACCESS_CONTROL']

        if payload["line_manager_response"]:
            if self.tenant_access_control[headers['Tenant-Id']].get('is_release_date_needed', True):
                if line_manager_approval_response.check_release_date_cut_off(payload['release_date']) is False:
                    return {'response': False, 'status_code': Status.HTTP_202_ACCEPTED, 'message': 'Release date should below 2 months'}

        result = line_manager_approval_response.line_manager_approval(payload, headers)

        if result["response"]:
            result = {'response': True, 'status_code': Status.HTTP_201_CREATED}
            return  result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        elif result['status_code'] == Status.HTTP_500_INTERNAL_SERVER_ERROR:
            return result, Status.HTTP_500_INTERNAL_SERVER_ERROR
        return result, Status.HTTP_202_ACCEPTED


class JobCardInfo(Resource):
    """This is a class for pushing job card info logs into logging store."""

    def post(self):
        try:
            schema = smart_jobs_validations.JobCardInfoSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        job_card_info = JobCardInfoController()
        result = job_card_info.job_card_info(payload,request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        else:
            return result, Status.HTTP_201_CREATED


class CandidateMetadata(Resource):
    def get(self, candidate_id):
        metadata = CandidateMetaDataController()
        result = metadata.candidate_metadata(candidate_id, request.headers, job_id=request.args.get('job_id'))
        if result['response']:
            return result, Status.HTTP_200_OK

        return result, Status.HTTP_202_ACCEPTED


class JobSearchApplyFilter(Resource):
    """This is a class for job search apply filter."""

    def post(self):
        """POST method for job search aply filter"""
        try:
            schema = smart_jobs_validations.JobSearchApplyFilterSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        job_search = JobSearchApplyFilterController()

        results = job_search.search_for_jobs_apply_filter(payload, request.headers)
        if results['response']:
            return results, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        elif results['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return results, Status.HTTP_400_BAD_REQUEST
        return results, Status.HTTP_202_ACCEPTED


class InterestedJobRead(Resource):
    """
    This API is used for fetching interested jobs of corresponding candidate
    """
    def get(self, candidate_id):
        interested_jobs = ExpressInterestController()
        results = interested_jobs.list_interested_job(candidate_id, request.headers)
        if results['success']:
            return {"results": results['results'], "response": results['success']}, Status.HTTP_200_OK
        elif results['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return results, Status.HTTP_401_UNAUTHORIZED
        return results, Status.HTTP_202_ACCEPTED


class AutoApprovalTemp(Resource):
    def post(self):
        line_manager_approval_response = LineMangerApprovalController()
        payload, headers = request.get_json(), request.headers
        self.tenant_access_control = app.config['TENANT_ACCESS_CONTROL']
        result = line_manager_approval_response.line_manager_approval_temp(payload, headers)
        if result["response"]:
            result = {'response': True, 'status_code': Status.HTTP_201_CREATED}
            return  result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        elif result['status_code'] == Status.HTTP_500_INTERNAL_SERVER_ERROR:
            return result, Status.HTTP_500_INTERNAL_SERVER_ERROR
        return result, Status.HTTP_202_ACCEPTED
