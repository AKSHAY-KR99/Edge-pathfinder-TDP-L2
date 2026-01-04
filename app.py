"""app module"""

import os
from sys import exit as sys_exit
import rollbar
import rollbar.contrib.flask
import json
# from flask_jwt_extended import JWTManager
from flask_restful import Api
from flask import Flask, Blueprint, got_request_exception, request
from flask_cors import CORS

from twisted.web.server import Site
from twisted.internet import reactor
from twisted.web.wsgi import WSGIResource
from twisted.python.threadpool import ThreadPool

from config_manager.config_manager import ConsulConfigManager, FileConfigManager
from utils.request_controller import RequestsController
from services.logging_service import LoggingService

app = Flask(__name__)
if 'CONSUL_HOST' in os.environ and 'CONSUL_PORT' in os.environ and os.environ['CONSUL_HOST'] != 'None' and \
        os.environ['CONSUL_PORT'] != 'None' and os.environ['CONSUL_PATH'] != 'None' and \
        os.environ.get('CONSUL_HTTP_SCHEME') != 'None':
    configs = ConsulConfigManager(os.environ.get('CONSUL_HOST'), os.environ.get('CONSUL_PORT'),
                                  os.environ.get('CONSUL_PATH'), os.environ.get('CONSUL_HTTP_SCHEME'))
elif 'L2_CONFIG_PATH' in os.environ and os.environ['L2_CONFIG_PATH'] != 'None':
    configs = FileConfigManager(os.environ.get('L2_CONFIG_PATH'))
else:
    print('No Configuration Manager Found')
    sys_exit(1)

with open("policy_response.json", 'r') as j:
    policy_data = j.read()
    policy_data = json.loads(policy_data)
policy_notifications = {}
policy_subject = {}
for policy in policy_data:
    policy_notifications[policy["policy_name"]] = policy["policy_response"]
    policy_subject[policy["policy_name"]] = policy["subject"] if policy.get("subject") else None

with open("line_manager_mail_notification.json", 'r') as j:
    line_manager_mail_info = j.read()
    line_manager_mail_info = json.loads(line_manager_mail_info)

with open("forgot_password_notification_mail.json", 'r') as j:
    forgot_password_info = j.read()
    forgot_password_info = json.loads(forgot_password_info)


@app.before_request
def before_request_callback():
    get_headers = dict(request.headers)
    if 'Host' in get_headers.keys():
        del get_headers['Host']
    if 'Accept-Encoding' in get_headers.keys():
        del get_headers['Accept-Encoding']
    get_headers['Content-Type'] = 'application/json'
    get_headers['X-Content-Type-Options'] = 'nosniff'
    get_headers['Cache-Control'] = 'no-store'
    get_headers['Content-Security-Policy'] = "frame-ancestors 'none'"
    get_headers['X-Frame-Options'] = 'DENY'
    get_headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    request.headers = get_headers


# @app.before_first_request
# def add_monitoring():
#     """ Integration of Rollbar """
#     rollbar.init(
#         configs.get_config_data('rollbar').get('key'),
#         configs.get_config_data('rollbar').get('env'),
#         root=os.path.dirname(os.path.realpath(__file__)),
#     )
#     got_request_exception.connect(rollbar.contrib.flask.report_exception, app)


# jwt = JWTManager(app)

api_bp = Blueprint('api', __name__)
CORS(api_bp, send_wildcard=True)
api = Api(api_bp)
from routes import profile_manager, smart_jobs, masters, demand_specializations, career_progression, auth, email, dashboard, tenant_access_control


# App Level Configuration Variables

app.config['SECRET_KEY'] = configs.get_config_data('app').get('secret_key')
app.config['DATA_PUSH_POOL_MIN_SIZE'] = configs.get_config_data('app').get("DATA_PUSH_POOL_MIN_SIZE",50)
app.config['DATA_PUSH_POOL_MAX_SIZE'] = configs.get_config_data('app').get("DATA_PUSH_POOL_MAX_SIZE",50)
app.config.setdefault('JWT_ALGORITHM', 'HS256')
app.config['PLATFORM_URL'] = configs.get_config_data('platform').get('platform_url')
app.config['PLATFORM_MASTERS_URL'] = configs.get_config_data('platform').get('platform_masters_url')
app.config['PLATFORM_AUTH_URL'] = configs.get_config_data('platform').get('platform_auth_url')
app.config['PLATFORM_MAIL_URL'] = configs.get_config_data('platform').get('platform_mail_url')
app.config['MAIL_CHIMP_URL'] = configs.get_config_data('mail_chimp').get('mail_chimp_url')
app.config['LOGGING_URL'] = configs.get_config_data('logging_service').get('logging_url')
app.config['LOGGING_APP_ID'] = configs.get_config_data('logging_service').get('app_id')
app.config['LOGGING_CLIENT_ID'] = configs.get_config_data('logging_service').get('client_id')
app.config['LOGGING_PRODUCT_ID'] = configs.get_config_data('logging_service').get('product_id')
app.config['IS_LOGGING'] = configs.get_config_data('logging_service').get('is_logging', False)
app.config['PATHFINDER_URL'] = configs.get_config_data('pathfinder').get('pathfinder_url')
app.config['REQUESTS'] = RequestsController(**configs.get_config_data('requests'))
app.config['JSON_REQUEST_HEADERS'] = {'Content-Type': 'application/json'}
app.config['LOGGER'] = LoggingService()
app.config['FORGOT_PASSWORD_LINK']= configs.get_config_data('forgot_password').get('forgot_password_page_url')
app.config['TENANT_ACCESS_CONTROL'] = configs.get_config_data('tenant_access_control')
app.config['IWO_URL'] = configs.get_config_data('iwo_url').get('iwo_url')

# Config for SSO Implementation ; check the config template for the additions
app.config['SSO_SERVICE_BASE_URL'] = configs.get_config_data('sso_service').get('sso_service_base_url')
# Authentication API
api.add_resource(auth.Authentication, '/pf/v1/login')

# Health Check
api.add_resource(auth.HealthCheck, '/health-check')

# Forgot password APIs
api.add_resource(auth.ForgotPassword, '/pf/v1/forgot_password')
api.add_resource(auth.ForgotPasswordVerifyToken, '/pf/v1/forgot_password/verify_token')
api.add_resource(auth.ResetPassword, '/pf/v1/reset_password')

# Tenant Access control API
api.add_resource(tenant_access_control.TenantAccessControl, '/pf/v1/tenant_access_control')

# Pathfinder APIs
api.add_resource(profile_manager.VisaDetailsRead, '/api/visa_details/<candidate_id>')
api.add_resource(profile_manager.VisaDetailsWrite, '/api/visa_details', '/api/visa_details/<visa_id>')
api.add_resource(profile_manager.Employee, '/api/employees/<candidate_id>/')
api.add_resource(profile_manager.EmployeePicture, '/pf/v1/upload_picture')
api.add_resource(profile_manager.EmployeeCertificate, '/pf/v1/upload_certificate')
api.add_resource(
    profile_manager.EmployeeSkillList,
    '/pf/v1/skills', '/pf/v1/skills/<candidate_id>',
    '/pf/v1/delete_candidate_skill/<skill_id>'
)
api.add_resource(profile_manager.ProjectList, '/api/projects/<candidate_id>')
api.add_resource(profile_manager.ProjectEmployee, '/api/projects/<candidate_id>/employees/')
api.add_resource(profile_manager.CertificateRead, '/api/certificates/<candidate_id>')
api.add_resource(profile_manager.CertificateWrite, '/api/certificates', '/api/certificates/<certificate_id>')
api.add_resource(profile_manager.EducationRead, '/api/education/<candidate_id>')
api.add_resource(profile_manager.EducationWrite, '/api/education', '/api/education/<education_id>')
api.add_resource(profile_manager.WorkExperienceRead, '/api/work_experience/<candidate_id>')
api.add_resource(
    profile_manager.WorkExperienceWrite, '/api/work_experience', '/api/work_experience/<work_experience_id>'
)
api.add_resource(profile_manager.SpecializationRead, '/api/specialization/<candidate_id>')
api.add_resource(profile_manager.PreferencesWrite, '/api/preferences')
api.add_resource(profile_manager.PreferencesRead, '/api/preferences/<candidate_id>')
api.add_resource(profile_manager.ProfileCompletion, '/api/profile_completion/<candidate_id>')

# Profile Manager APIs
api.add_resource(profile_manager.EmployeeResume, '/pf/v1/upload_resume')
api.add_resource(profile_manager.FetchResumeSkills, '/pf/v1/fetch_resume_skills')
api.add_resource(profile_manager.DeleteEmployeeResume, '/pf/v1/delete_resume/<candidate_id>')
api.add_resource(profile_manager.EmployeeSocialProfileWrite, '/pf/v1/update_social_profile')
api.add_resource(profile_manager.ApplicableDomain,
                 '/pf/v1/applicable_domains', '/pf/v1/applicable_domains/<candidate_id>')
api.add_resource(profile_manager.ApplicableTitles,
                 '/pf/v1/applicable_titles', '/pf/v1/applicable_titles/<candidate_id>')

# SmartJob APIs
api.add_resource(smart_jobs.JobRecommendations, '/pf/v1/job_recommendations/<candidate_id>/<pg_no>')
api.add_resource(smart_jobs.AppliedJobs, '/pf/v1/applied_jobs/<candidate_id>', '/pf/v1/applied_jobs/<candidate_id>/<job_id>')
api.add_resource(smart_jobs.Bookmarks, '/pf/v1/bookmarks/<candidate_id>', '/pf/v1/bookmarks')
api.add_resource(smart_jobs.UnBookmark, '/pf/v1/un_bookmark/<bookmark_id>')
api.add_resource(smart_jobs.JobSummary, '/pf/v1/job_summary/<job_id>')
api.add_resource(smart_jobs.JobDescription, '/pf/v1/job_description/<job_id>')
api.add_resource(smart_jobs.ProjectDetails, '/pf/v1/project_details/<job_id>')
api.add_resource(smart_jobs.FetchTeam, '/pf/v1/fetch_team/<job_id>')
api.add_resource(smart_jobs.SkillGap, '/pf/v1/skill_gap/<candidate_id>/<job_id>')
api.add_resource(smart_jobs.JobCertificate, '/pf/v1/job_certificate/<job_id>')
api.add_resource(smart_jobs.ApplyJob, '/pf/v1/apply_job')
api.add_resource(smart_jobs.ExpressInterest, '/pf/v1/express_interest')
api.add_resource(smart_jobs.JobFeedback, '/pf/v1/job_feedback')
api.add_resource(smart_jobs.ApplyFilters, '/pf/v1/apply_filters')
api.add_resource(smart_jobs.FetchFilter, '/pf/v1/filters/<candidate_id>/<app_id>')
api.add_resource(smart_jobs.JobSearch, '/pf/v1/job_search')
api.add_resource(smart_jobs.JobSearchApplyFilter, '/pf/v1/Job_Search_Apply_Filter')
api.add_resource(
    smart_jobs.LineManagerApproval, '/pf/v1/line_manager_approval'
)
api.add_resource(smart_jobs.JobCardInfo, '/pf/v1/job_card_info')
api.add_resource(smart_jobs.CandidateMetadata,'/pf/v1/candidate_metadata/<candidate_id>')
api.add_resource(smart_jobs.ResultFilters, '/pf/v1/result_filters')
api.add_resource(smart_jobs.InterestedJobRead, '/pf/v1/interested_job/<candidate_id>')

# Master APIs
api.add_resource(masters.AccountSuggestions, '/pf/v1/account_suggestions/<search_string>')
api.add_resource(masters.DepartmentSuggestions, '/pf/v1/department_suggestions/<search_string>')
api.add_resource(masters.FunctionSuggestions, '/pf/v1/function_suggestions/<search_string>')
api.add_resource(masters.GradeSuggestions, '/pf/v1/grade_suggestions/<search_string>')
api.add_resource(masters.SubGradeSuggestions, '/pf/v1/sub_grade_suggestions/<search_string>')
api.add_resource(masters.LocationSuggestions, '/pf/v1/location_suggestions/<search_string>')
api.add_resource(masters.RoleSuggestions, '/pf/v1/role_suggestions/<search_string>')
api.add_resource(masters.SkillSuggestions, '/pf/v1/skill_suggestions/<search_string>')
api.add_resource(masters.TitleSuggestions, '/pf/v1/title_suggestions/<search_string>')
api.add_resource(masters.DomainSuggestions, '/pf/v1/domain_suggestions/<search_string>')
api.add_resource(masters.CompanySuggestions, '/pf/v1/company_suggestions/<search_string>')
api.add_resource(masters.InstituteSuggestions, '/pf/v1/institute_suggestions/<search_string>')
api.add_resource(masters.ManagerSuggestions, '/pf/v1/manager_suggestions/<search_string>')
api.add_resource(masters.JobFamilySuggestions, '/pf/v1/job_family_suggestions/<search_string>')
api.add_resource(masters.ResumeDownload, '/pf/v1/resume_download/<candidate_id>')
api.add_resource(masters.AddMembers, '/pf/v1/add_members/<search_string>')
api.add_resource(masters.CountrySuggestions, '/pf/v1/country_suggestions/<search_string>')
api.add_resource(masters.CertificateSuggestions, '/pf/v1/certificate_suggestions/<search_string>')
api.add_resource(masters.VisaSuggestions, '/pf/v1/visa_suggestions/<search_string>')
api.add_resource(masters.RoleToTitleRecommendations, '/pf/v1/role_to_title/<role>')
api.add_resource(masters.ProjectAutoSuggestions, '/pf/v1/project_auto_suggestions/<project>')
api.add_resource(masters.DataSharingResource, '/pf/v1/data/share/<table_name>')

# Demand Specialization APIs
api.add_resource(demand_specializations.SpecializationRecommendation,
                 '/pf/v1/specialization_recommendations/<candidate_id>')
api.add_resource(demand_specializations.SpecializationFeedback, '/pf/v1/specialization_feedback')
api.add_resource(demand_specializations.AddInterestedSpecialization,
                 '/pf/v1/add_interested_specialization')
api.add_resource(demand_specializations.FetchInterestedSpecialization,
                 '/pf/v1/fetch_interested_specializations/<candidate_id>')
api.add_resource(demand_specializations.FetchProfileSpecialization,
                 '/pf/v1/fetch_profile_specialization/<candidate_id>')
api.add_resource(demand_specializations.CreateSpecialization, '/pf/v1/create_specialization')
api.add_resource(masters.SkillTrending, '/pf/v1/skill_trending/<skill>')
api.add_resource(demand_specializations.FetchRecommendedSkills, '/pf/v1/fetch_recommended_skills/<candidate_id>')
api.add_resource(demand_specializations.AddInterestInSkill, '/pf/v1/add_interested_skill')
api.add_resource(demand_specializations.SkillFeedback, '/pf/v1/skill_feedback')
api.add_resource(demand_specializations.FetchInterestedSkills, '/pf/v1/fetch_interested_skills/<candidate_id>')
api.add_resource(demand_specializations.RevokeInterestSpecialization, '/pf/v1/revoke_interest_specialization')
api.add_resource(demand_specializations.RevokeInterestInSkill, '/pf/v1/revoke_interest_skill')
api.add_resource(demand_specializations.FetchCurrentStatus, '/pf/v1/fetch_current_status/<candidate_id>')
api.add_resource(demand_specializations.FetchInProgressCourses, '/pf/v1/fetch_in_progress_courses/<candidate_id>')

# Career Progression APIs
api.add_resource(career_progression.CareerPathRecommendations,
                 '/pf/v1/career_path_recommendations/<candidate_id>')
api.add_resource(career_progression.RoleDetails, '/pf/v1/role_details/<role_id>')
api.add_resource(career_progression.RoleToSkillRecommendations,
                 '/pf/v1/role_to_skill_recommendations/<role_name>/<candidate_id>', '/pf/v1/title_skills')
api.add_resource(career_progression.FetchJobsOnRole, '/pf/v1/fetch_jobs_on_role/<role_id>/<candidate_id>')
api.add_resource(career_progression.ExpressInterestRole, '/pf/v1/express_interest_role')
api.add_resource(career_progression.FetchRoleSpecializations,
                 '/pf/v1/fetch_role_specializations/<candidate_id>/<role_name>')
api.add_resource(career_progression.InterestedCareerPath,
                 '/pf/v1/interested_career_path/<candidate_id>')
api.add_resource(career_progression.BookmarkCareerPath,
                 '/pf/v1/bookmark_career_paths', '/pf/v1/bookmark_career_paths/<career_path_id>')
api.add_resource(career_progression.FetchBookmarkedCareerPaths,
                 '/pf/v1/fetch_bookmarked_career_paths/<candidate_id>')
api.add_resource(career_progression.CreateCareerPath, '/pf/v1/create_career_path')
api.add_resource(career_progression.FetchCompletedCourses,
                 '/pf/v1/fetch_completed_courses/<candidate_id>')
api.add_resource(career_progression.CareerStats, '/pf/v1/career_stats/<candidate_id>/<role_id>')
api.add_resource(career_progression.RevokeCareerPathInterest, '/pf/v1/revoke_interested_career_path')
api.add_resource(
    career_progression.FetchCourses, '/pf/v1/fetch_courses_by_skill/<skill>', '/pf/v1/fetch_courses_by_skills'
)
api.add_resource(career_progression.AddInterestedCourses, '/pf/v1/add_interested_courses')
api.add_resource(career_progression.MarkCompletedCourses, '/pf/v1/mark_interested_courses')
api.add_resource(
    career_progression.CourseSkills, '/pf/v1/course_skill', '/pf/v1/course_skill/<candidate_id>/<course_id>/<skill>'
)

# mailers
api.add_resource(email.TeaserEmailer, '/pf/teaser_email')
api.add_resource(email.OnboardingEmailer, '/pf/onboarding_email')
api.add_resource(email.WelcomeEmailer, '/pf/welcome_email')

# dashboard
api.add_resource(dashboard.Dashboard, "/pf/v1/dashboard")
api.add_resource(dashboard.ProfileAnalysisCandidateList, '/pf/v1/profile_analysis/candidates')
api.add_resource(dashboard.ProfileStrengthCandidateList, '/pf/v1/profile_strength/candidates')
api.add_resource(
    dashboard.OrganisationalEntityPreferenceCandidateList,
    '/pf/v1/<entity>/organisational_preference'
)
api.add_resource(
    dashboard.OrganisationalPreferenceCandidateList,
    '/pf/v1/<entity>/organisational_preference/<preference_name>'
)
api.add_resource(
    dashboard.TopTrendingCandidatesList,
    '/pf/v1/trending_skills/<skill_name>'
)

api.add_resource(
    dashboard.InDemandCandidateList,
    '/pf/v1/in_demand_skills_specialization/candidates'
)
api.add_resource(
    dashboard.InterestedSpecializationCandidateList,
    '/pf/v1/interested_specialization/candidates'
)
api.add_resource(
    dashboard.InDemandskillsUserInterestDetailView,
    '/pf/v1/in_demand_skills_user_interest_details'
)
api.add_resource(
    dashboard.NewSpecializations,
    '/pf/v1/new_specialization_details'
)
api.add_resource(
    dashboard.SelectedCareerPath,
    '/pf/v1/selected_career_path_details'
)
api.add_resource(
    dashboard.ChoosenCareerPathDetails,
    '/pf/v1/choosen_career_path_details'
)
api.add_resource(
    dashboard.SmartJobsDetails,
    '/pf/v1/smart_jobs_details'
)
api.add_resource(
    dashboard.NewCareerPathDetails,
    '/pf/v1/new_career_path_details'
)
api.add_resource(
    dashboard.SmartJobsAppliedDetails,
    '/pf/v1/applied_smart_jobs_details'
)
api.add_resource(
    dashboard.TotalFilledSmartJobsDetails,
    '/pf/v1/total_filled_smart_jobs_details'
)
api.add_resource(
    dashboard.TotalHotSmartJobsDetails,
    '/pf/v1/hot_smart_jobs_details'
)
api.add_resource(dashboard.TopTrendingAndDetrendingSkills,'/pf/v1/trending_skills')
# dashboard summary view for each section
# /pf/v1/dashboard/profile/analysis
# /pf/v1/dashboard/profile/strength
api.add_resource(dashboard.ProfileAnalysisSummayView, '/pf/v1/dashboard/profile/analysis')
api.add_resource(dashboard.ProfileStrengthSummayView, '/pf/v1/dashboard/profile/strength')
api.add_resource(dashboard.OrganizationalPreferenceSummayView, '/pf/v1/dashboard/organizational/preference')
api.add_resource(dashboard.TopTrendingSkillSummaryView, '/pf/v1/dashboard/trending_skills')
api.add_resource(dashboard.InDemandSpecializationSummaryView, '/pf/v1/dashboard/in_demand_specialization')
api.add_resource(dashboard.UserInterestedSpecializationSummaryView, '/pf/v1/dashboard/user_interested/specialization')
api.add_resource(dashboard.SmartJobsSummaryView, '/pf/v1/dashboard/smart_jobs')
api.add_resource(dashboard.CareerPathwaySummaryView, '/pf/v1/dashboard/career_pathways')
api.add_resource(dashboard.SelectedCareerPathSummaryView, '/pf/v1/dashboard/selected_career_pathways')
api.add_resource(dashboard.NewCareerPathSummaryView, '/pf/v1/dashboard/new_career_pathways')

# Temporary changes for PF-3424
api.add_resource(
    smart_jobs.AutoApprovalTemp, '/pf/v1/auto_approve'
)

# SSO APIs
api.add_resource(auth.SSOLogin, '/pf/sso/login')      # SSO Login
api.add_resource(auth.SSOCallback, '/pf/sso/callback')  # SSO callback
api.add_resource(auth.SSOUserInfo, '/pf/sso/employee')  # SSO User info
api.add_resource(auth.SSOLogout, '/pf/sso/logout')  # SSO Logout
api.add_resource(auth.RefreshSSOToken, '/pf/sso/refresh')  # SSO refresh tokens
app.register_blueprint(api_bp)


def main(options):
    """main function"""
    app.debug = options.debug_mode
    port = options.app_port
    try:
        print('Running Twisted Server on Port: {}'.format(port))
        thread_pool = ThreadPool(app.config.get('DATA_PUSH_POOL_MIN_SIZE'), app.config.get('DATA_PUSH_POOL_MAX_SIZE'))
        thread_pool.start()
        reactor.addSystemEventTrigger('after', 'shutdown', thread_pool.stop)
        resource = WSGIResource(reactor, thread_pool, app)
        site = Site(resource)
        reactor.listenTCP(port, site, interface="0.0.0.0")
        if not reactor.running:
            reactor.run()
    except ImportError:
        sys_exit(1)
