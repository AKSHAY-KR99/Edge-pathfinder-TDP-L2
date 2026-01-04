"""pathfinder module"""

from datetime import datetime
from flask import request, jsonify
from flask_restful import Resource, reqparse
from marshmallow import ValidationError

from controllers.profile_manager.employee_controller import EmployeeController
from controllers.profile_manager.skills_controller import Skills
from controllers.profile_manager.project_controller import ProjectController
from controllers.profile_manager.certification_controller import Certification
from controllers.profile_manager.education_controller import Education
from controllers.profile_manager.work_experience_controller import WorkExperience
from controllers.profile_manager.specialization_controller import SpecializationController
from controllers.profile_manager.visa_details_controller import VisaDetailsController
from controllers.profile_manager.employee_social_profile_controller \
    import EmployeeSocialProfileController
from controllers.profile_manager.resume_controller import ResumeController
from controllers.profile_manager.preferences_controller import PreferencesController
from controllers.profile_manager.profile_completion_controller import ProfileCompletionController
from controllers.profile_manager.applicable_domains_controller import ApplicableDomainController
from controllers.profile_manager.applicable_titles_controller import ApplicableTitlesController
from controllers.profile_manager.upload_picture_controller import UploadPictureController
from controllers.profile_manager.upload_certificate_controller import UploadCertificateController

# express interest job parser
from exceptions.pathfinder_error import ErrorCode
from exceptions.pathfinder_exception import PathfinderException, CustomException, PathfinderUnauthorizedException
from services.schema_validations import profile_manager_validations
from utils.app_response import get_response
from utils.status import Status

express_parser = reqparse.RequestParser(bundle_errors=True)
express_parser.add_argument("candidate_id", required=True)
express_parser.add_argument("job_id", required=True)

# recommended job parser
recommend_parser = reqparse.RequestParser(bundle_errors=True)
recommend_parser.add_argument("status", choices=("active", "upcoming"), required=True)
recommend_parser.add_argument("skill", choices=("primary", "secondary", "other"), required=True)

# visa details parser
visa_details_parser = reqparse.RequestParser(bundle_errors=True)
visa_details_parser.add_argument("candidate_id", required=True)
visa_details_parser.add_argument("id", required=False)
visa_details_parser.add_argument("visa_type", required=True)
visa_details_parser.add_argument("country", required=True)
visa_details_parser.add_argument("valid_from")
visa_details_parser.add_argument("valid_till")

# social profile parser
social_profile_parser = reqparse.RequestParser(bundle_errors=True)
social_profile_parser.add_argument("candidate_id", required=True)
social_profile_parser.add_argument("linkedin")
social_profile_parser.add_argument("stackoverflow")
social_profile_parser.add_argument("twitter")
social_profile_parser.add_argument("github")

# project employee parser
project_employee_parser = reqparse.RequestParser(bundle_errors=True)
project_employee_parser.add_argument("candidate_id", required=True)
project_employee_parser.add_argument("project_id", required=True)
project_employee_parser.add_argument("assignment_start_date", required=True, )
project_employee_parser.add_argument("assignment_end_date", required=True, )
project_employee_parser.add_argument("role_id")
project_employee_parser.add_argument("skills", action="append")
project_employee_parser.add_argument("is_current_employee", type=bool)
project_employee_parser.add_argument("responsibilities")
project_employee_parser.add_argument("account_id", required=True)
project_employee_parser.add_argument("project_name", type=str, required=True)

project_employee_put_parser = reqparse.RequestParser(bundle_errors=True)
project_employee_put_parser.add_argument("candidate_id", required=True)
project_employee_put_parser.add_argument("project_id", required=True)
project_employee_put_parser.add_argument('id', required=False)
project_employee_put_parser.add_argument(
    "assignment_start_date", type=lambda x: datetime.strptime(x, "%Y-%m-%d")
)
project_employee_put_parser.add_argument(
    "assignment_end_date", type=lambda x: datetime.strptime(x, "%Y-%m-%d")
)
project_employee_put_parser.add_argument("role_id")
project_employee_put_parser.add_argument("skills", action="append")
project_employee_put_parser.add_argument("is_current_employee", type=bool)
project_employee_put_parser.add_argument("responsibilities")
project_employee_put_parser.add_argument("account_id", required=True)
project_employee_put_parser.add_argument("project_name", type=str, required=True)
project_employee_put_parser.add_argument("members", type=str, action="append")
project_employee_put_parser.add_argument("allocation_percentage")

# recommended job parser
recommend_parser = reqparse.RequestParser(bundle_errors=True)
recommend_parser.add_argument("status", choices=("active", "upcoming"), required=True)
recommend_parser.add_argument("skill", choices=("primary", "secondary", "other"), required=True)


class VisaDetailsWrite(Resource):
    """This is a class for visa details write."""

    def post(self):
        """POST method for visa_details_write"""
        try:
            schema = profile_manager_validations.VisaDetailsWriteSchema()
            schema.load(request.get_json(), partial=("id",))
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        emp_visa_details = VisaDetailsController()
        args = visa_details_parser.parse_args()
        args['headers'] = request.headers
        result = emp_visa_details.save_new_visa_details(**args)
        if result['response']: # @ [PF-2101]
            if result['status_code'] == Status.HTTP_201_CREATED:
                return result, Status.HTTP_201_CREATED
            elif result['status_code'] == Status.HTTP_200_OK:
                return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED

    def put(self):
        """PUT method for update visa_details_write"""
        try:
            schema = profile_manager_validations.VisaDetailsWriteSchema()
            schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        emp_visa_details = VisaDetailsController()
        args = visa_details_parser.parse_args()
        args['headers'] = request.headers
        result = emp_visa_details.update_visa_details(**args)
        if result['response']: # @ [PF-2101]
            return result, result['status_code'] 
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED

    def delete(self, visa_id):
        visa_details = VisaDetailsController()
        result = visa_details.delete_visa_details(visa_id, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class VisaDetailsRead(Resource):
    """This is a class for visa details read."""

    def get(self, candidate_id):
        """GET method for visa_details_read"""
        emp_visa_details = VisaDetailsController()
        result = emp_visa_details. \
            get_visa_details_by_id(candidate_id, request.headers)
        if isinstance(result, list):
            return result, Status.HTTP_200_OK
        elif isinstance(result, dict):
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result is False:
            return {'response': False,
                    'message': 'Visa Details not Found'}, Status.HTTP_202_ACCEPTED


class EmployeeSocialProfileWrite(Resource):
    """This is a class for employee social profile write."""

    def put(self):
        """PUT method for social_profile_write"""
        try:
            schema = profile_manager_validations.SocialProfileSchema()
            schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        emp_social_profile = EmployeeSocialProfileController()
        args = social_profile_parser.parse_args()
        args['headers'] = request.headers
        result = emp_social_profile. \
            update_employee_social_profile(**args)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class ProfileCompletion(Resource):
    """This is a class for profile completion."""

    def get(self, candidate_id):
        """GET method for profile_completion"""
        profile_completion = ProfileCompletionController()
        result = profile_completion. \
            get_profile_completion_details(candidate_id, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class Employee(Resource):
    """This is a class for an employee."""

    def get(self, candidate_id):
        """GET method for employee"""
        emp = EmployeeController()
        result = emp.get_employee_by_id(candidate_id, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED

    def put(self, candidate_id):
        """PUT method for update an employee"""
        emp = EmployeeController()
        args = request.get_json()
        picture_url = None
        if "file" in args:
            blob = ResumeController(
                allowed_mime_types=["image/png",
                                    "image/jpg", "image/jpeg"],
                allowed_file_size=2000000,  # Max file size allowed is 2MB.
            )
            picture_url = blob.save_file(
                container="images", file_name=args["file_name"],
                data=args["file"]
            )
        if 'picture_url' in args:
            args["picture_url"] = picture_url
        result = emp.update_an_employee(candidate_id, args, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class EmployeeResume(Resource):
    """This is a class for employee resume."""

    def post(self):
        """POST method for employee resume."""
        try:
            schema = profile_manager_validations.EmployeeResumeSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        resume = ResumeController(
            allowed_mime_types=[
                "text/rtf",
                "application/pdf",
                "application/msword",
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            ],
            allowed_file_size=50000000,
        )
        result = resume.upload_resume(payload['candidate_id'],
                                      payload['resume_text'], payload['file_name'], request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED

    def put(self):
        data = request.get_json()
        resume = ResumeController()
        result = resume.update_candidate_onboarding_status(data, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class FetchResumeSkills(Resource):
    """This is a class for fetching employee resume."""

    def post(self):
        """POST method for fetch employee resume."""
        try:
            schema = profile_manager_validations.EmployeeResumeSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        resume = ResumeController(
            allowed_mime_types=[
                "application/pdf",
                "application/msword",
                "application/vnd.openxmlformats-officedocument."
                "wordprocessingml.document",
            ],
            allowed_file_size=50000000,
        )
        result = resume.get_resume(payload['candidate_id'], request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class DeleteEmployeeResume(Resource):
    """This is a class for employee resume."""

    def delete(self, candidate_id):
        try:
            resume = ResumeController()
            result = resume.delete_candidate_resume(candidate_id, request.headers)
            return get_response(result, message="Resume deleted"), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR


class EmployeeSkillList(Resource):
    """This is a class for employee skill list"""

    def get(self, candidate_id):
        """GET method for employee_skill_list"""
        try:
            skills = Skills()
            result = skills.get_all_employee_skills(candidate_id, request.headers)
            return get_response(result), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

    def post(self):
        """POST method for employee_skill_list """
        try:
            schema = profile_manager_validations.EmployeeSkillListSchema()
            for each_skill in request.get_json():
                schema.load(each_skill, partial=('id',))
            payload = request.get_json()
            skills = Skills()
            result = skills.save_new_skill(payload, request.headers)
            return get_response(result, code=2010), Status.HTTP_201_CREATED
        except ValidationError as err:
            return get_response(None, err.messages, ErrorCode.BAD_REQUEST.value, False), 400
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

    def put(self):
        """PUT method for employee_skill_list"""
        try:
            schema = profile_manager_validations.EmployeeSkillListSchema()
            for each_skill in request.get_json():
                schema.load(each_skill)
            skills = Skills()
            args = request.get_json()
            result = skills.update_skill(args, request.headers)
            return get_response(result, code=2010), Status.HTTP_201_CREATED
        except ValidationError as err:
            return get_response(None, err.messages, ErrorCode.BAD_REQUEST.value, False), Status.HTTP_400_BAD_REQUEST
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

    def delete(self, skill_id):
        """DELETE method for employee_skill_list"""
        try:
            skills = Skills()
            result = skills.delete_skill(skill_id, request.headers)
            return get_response(result, message="skill deleted"), Status.HTTP_200_OK
        except ValidationError as err:
            return get_response(None, err.messages, ErrorCode.BAD_REQUEST.value, False), Status.HTTP_400_BAD_REQUEST
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR


class ProjectList(Resource):
    """This is a class for project list."""

    def get(self, candidate_id):
        """GET method for project_list"""
        projects = ProjectController()
        result = projects.get_all_project_employee(candidate_id, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class ProjectEmployee(Resource):
    """This is a  class for project employee."""

    def post(self):
        """POSt method for project employee"""
        try:
            schema = profile_manager_validations.ProjectEmployeeSchema()
            schema.load(request.get_json(), partial=('id',))
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        projects = ProjectController()
        args = project_employee_parser.parse_args()
        result = projects.save_a_project_employee(args, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED

    def put(self, candidate_id):
        """PUT method for project employee"""
        try:
            schema = profile_manager_validations.ProjectEmployeeSchema()
            schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        projects = ProjectController()
        args = project_employee_put_parser.parse_args()
        result = projects.update_a_project_employee(candidate_id, args, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class CertificateRead(Resource):
    """This is a class for certificate read."""

    def get(self, candidate_id):
        """GET method for certificate read"""
        try:
            certificate = Certification()
            result = certificate.get_employee_certificates_by_id(candidate_id, request.headers)
            return get_response(result), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR


class CertificateWrite(Resource):
    """This is a class for certificate write."""

    def post(self):
        """POSt method for certificate_write"""
        try:
            schema = profile_manager_validations.CertificateSchema()
            payload = schema.load(request.get_json(), partial=('id',))
            certificate = Certification()

            payload['skills'] = list(set(payload['skills']))
            saved_file_url = certificate.check_file(payload, request.headers)
            if saved_file_url:
                payload["image_url"] = saved_file_url
            result = certificate.save_new_certificate(payload, request.headers)
            return result, result['status_code']
        except ValidationError as err:
            return get_response(None, err.messages, ErrorCode.BAD_REQUEST.value, False), 400
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

    def put(self):
        """PUT method for certificate write"""
        try:
            schema = profile_manager_validations.CertificateSchema()
            payload = schema.load(request.get_json())
            certificate = Certification()
            payload['skills'] = list(set(payload['skills']))
            saved_file_url = certificate.check_file(payload, request.headers)
            if saved_file_url:
                payload["image_url"] = saved_file_url
            result = certificate.update_certificate(payload, request.headers)
            return result, result['status_code']
        except ValidationError as err:
            return get_response(None, err.messages, ErrorCode.BAD_REQUEST.value, False), 400
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

    def delete(self, certificate_id):
        try:
            certificate = Certification()
            result = certificate.delete_certification(certificate_id, request.headers)
            return get_response(result, message="Certificate deleted"), Status.HTTP_200_OK
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR


class EducationRead(Resource):
    """This is a class for education read."""

    def get(self, candidate_id):
        """GET method for education read"""
        education = Education()
        result = education.get_employee_education_by_id(candidate_id, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class EducationWrite(Resource):
    """This is a class for education write."""

    def post(self):
        """POST method for education write"""
        try:
            schema = profile_manager_validations.EducationSchema()
            payload = schema.load(request.get_json(), partial=('id',))
            education = Education()
            education_data = payload
            result = education.save_new_education(education_data, request.headers)
            if result['response']:  # @ [PF-2410]
                if result['status_code'] == Status.HTTP_201_CREATED:
                    return result, Status.HTTP_201_CREATED
                elif result['status_code'] == Status.HTTP_200_OK:
                    return result, Status.HTTP_200_OK
            elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
                return result, Status.HTTP_401_UNAUTHORIZED
            elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
                return result, Status.HTTP_400_BAD_REQUEST
            return result, Status.HTTP_202_ACCEPTED
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        except Exception as err:
            return {'response': 'failure', 'message': 'Something went wrong'}, \
                    Status.HTTP_500_INTERNAL_SERVER_ERROR

    def put(self):
        """PUT method for education write"""
        try:
            schema = profile_manager_validations.EducationSchema()
            payload = schema.load(request.get_json())
            education = Education()
            education_data = payload
            result = education.update_education(education_data, request.headers)
            if result['response']:  # @ [PF-2410]
                return result, result['status_code']
            elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
                return result, Status.HTTP_401_UNAUTHORIZED
            elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
                return result, Status.HTTP_400_BAD_REQUEST
            return result, Status.HTTP_202_ACCEPTED
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        except Exception as err:
            return {'response': 'failure', 'message': 'Something went wrong'}, \
                    Status.HTTP_500_INTERNAL_SERVER_ERROR

    def delete(self, education_id):
        education = Education()
        result = education.delete_education(education_id, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class WorkExperienceRead(Resource):
    """This is a class for work experience read"""

    def get(self, candidate_id):
        """GET method for work experience read"""
        work_experience = WorkExperience()
        result = work_experience.get_employee_work_experience_by_id(candidate_id, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class WorkExperienceWrite(Resource):
    """This is a class for work experience write."""

    def post(self):
        """POSt method for work experience write"""
        try:
            schema = profile_manager_validations.WorkExperienceSchema()
            payload = schema.load(request.get_json(), partial=('id',))
            work_experience = WorkExperience()
            work_experience_data = payload
            result = work_experience.save_new_work_experience(work_experience_data, request.headers)
            return get_response(**result), Status.HTTP_200_OK
        except ValidationError as err:
            return get_response(None, err.messages, ErrorCode.BAD_REQUEST.value, False), 400
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

    def put(self):
        """PUT method for work experience write"""
        try:
            schema = profile_manager_validations.WorkExperienceSchema()
            payload = schema.load(request.get_json())
            work_experience = WorkExperience()
            result = work_experience.update_work_experience(payload, request.headers)
            return get_response(**result), Status.HTTP_200_OK
        except ValidationError as err:
            return get_response(None, err.messages, ErrorCode.BAD_REQUEST.value, False), 400
        except (PathfinderException, CustomException) as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_400_BAD_REQUEST
        except PathfinderUnauthorizedException as err:
            return get_response(None, err.messages, err.code, False), Status.HTTP_401_UNAUTHORIZED
        except Exception as err:
            return get_response('failure', 'Something went wrong', 5000, False), Status.HTTP_500_INTERNAL_SERVER_ERROR

    def delete(self, work_experience_id):
            work_experience = WorkExperience()
            result = work_experience.delete_work_experience(work_experience_id, request.headers)
            if result['response']:
                return result, Status.HTTP_201_CREATED
            elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
                return result, Status.HTTP_401_UNAUTHORIZED
            return result, Status.HTTP_202_ACCEPTED


class SpecializationRead(Resource):
    """This is a class for specialization read."""

    def get(self, candidate_id):
        """GET method for specialization_read"""
        specialization = SpecializationController()
        result = specialization.get_specializations_by_id(candidate_id, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class PreferencesWrite(Resource):
    """This is a class for preferences write."""

    def post(self):
        """POST method for preferences write"""
        try:
            schema = profile_manager_validations.PreferencesSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        emp_preferences = PreferencesController()
        result = emp_preferences.save_new_preferences(payload, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class PreferencesRead(Resource):
    """This is a class for preferences read."""

    def get(self, candidate_id):
        """GET method for preferences_read"""
        emp_preferences = PreferencesController()
        result = emp_preferences.get_preferences_details_by_id(candidate_id, request.headers)
        if isinstance(result, list):
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED


class ApplicableDomain(Resource):
    """This is a class for applicable domain"""

    def get(self, candidate_id):
        """GET method for applicable domain"""
        applicable_domains = ApplicableDomainController()
        result = applicable_domains.get_applicable_domain_by_id(candidate_id, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED

    def post(self):
        """POST method for applicable domain"""
        try:
            schema = profile_manager_validations.ApplicableDomainSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST

        applicable_domains = ApplicableDomainController()
        result = applicable_domains.add_applicable_domains(payload, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class ApplicableTitles(Resource):
    """This is a class for applicable titles."""

    def get(self, candidate_id):
        """GET method for applicable_titles"""
        applicable_titles = ApplicableTitlesController()
        result = applicable_titles.get_applicable_titles_by_id(candidate_id, request.headers)
        if result['response']:
            return result, Status.HTTP_200_OK
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_202_ACCEPTED

    def post(self):
        """POST method for applicable_titles"""
        try:
            schema = profile_manager_validations.ApplicableTitlesSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        applicable_titles = ApplicableTitlesController()
        result = applicable_titles.add_applicable_titles(payload, request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class EmployeePicture(Resource):
    """This is a class for employee picture."""

    def post(self):
        """POST method for employee picture"""
        data = request.get_json()
        picture = UploadPictureController(
            allowed_mime_types=[
                "application/png",
                "application/jpg",
                "application/jpeg",
            ],
            allowed_file_size=50000000,
        )
        result = picture.upload_picture(data['candidate_id'],
                                        data['picture'], data['extension_type'], request.headers)
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED


class EmployeeCertificate(Resource):
    """This is a class for employee certificate."""

    def post(self):
        """POST method for employee certificate"""
        try:
            schema = profile_manager_validations.EmployeeCertificateSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        data = payload
        certificate = UploadCertificateController(
            allowed_mime_types=[
                "application/png",
                "application/jpg",
                "application/jpeg",
            ],
            allowed_file_size=50000000,
        )
        result = certificate.upload_certificate(
            data['candidate_id'],
            data['certificate'],
            data['extension_type'],
            data['file_name'],
            data['id'],
            request.headers
        )
        if result['response']:
            return result, Status.HTTP_201_CREATED
        elif result['status_code'] == Status.HTTP_401_UNAUTHORIZED:
            return result, Status.HTTP_401_UNAUTHORIZED
        elif result['status_code'] == Status.HTTP_400_BAD_REQUEST:
            return result, Status.HTTP_400_BAD_REQUEST
        return result, Status.HTTP_202_ACCEPTED
