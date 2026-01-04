""""project_controller module"""

import json
from datetime import datetime
from operator import itemgetter

from utils.status import Status


class ProjectController:
    """This is a class for project controller."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def get_all_project_employee(self, candidate_id, headers):
        """returns all_project_employee"""
        project_employees = self.requests.\
            get('{}/project_candidate/{}'.format(str(self.platform_url), candidate_id), headers=headers, allow_redirects=True)
        if project_employees.status_code == Status.HTTP_200_OK:
            project_data = project_employees.json()
            projects = sorted(project_data['results'],
                              key=itemgetter('assignment_start_date', 'project_name'),
                              reverse=True)
            formatted_projects_data = []
            for project in projects:
                temp_project = project
                temp_project['assignment_start_date'] = datetime.strftime(
                    datetime.strptime(temp_project['assignment_start_date'],
                                      '%Y-%m-%d'), '%d-%b-%Y')
                if temp_project['assignment_end_date']:
                    temp_project['assignment_end_date'] = datetime.strftime(
                        datetime.strptime(temp_project['assignment_end_date'],
                                          '%Y-%m-%d'), '%d-%b-%Y')
                formatted_projects_data.append(temp_project)
            project_data['results'] = formatted_projects_data
            project_data['total_count'] = len(formatted_projects_data)
            project_data['response'] = True
            return project_data
        elif project_employees.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': project_employees.status_code}
        else:
            return {
                'response': False,
                'message': 'Unable to fetch Projects',
                'status_code': project_employees.status_code
            }

    def save_a_project_employee(self, data, headers):
        """method for save_a_project_employee"""
        result = self.requests.\
            post('{}/project_candidate'.format(str(self.platform_url)),
                               data=json.dumps(data), headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'endpoint': 'save_a_project_employee',
                    'data': data
                }
            }
            self.logger.log_metrics(logging_payload)
            return result.json()
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        else:
            return {
                'response': False,
                'message': 'Unable to add Project',
                'status_code': result.status_code
            }

    def update_a_project_employee(self, candidte_id, data, headers):
        """PUT method for update an project_employee"""
        data['assignment_start_date'] = data['assignment_start_date'].\
            strftime('%Y-%m-%d')
        if data.get("assignment_end_date"):
            data['assignment_end_date'] = data['assignment_end_date'].\
                strftime('%Y-%m-%d')
            if data['assignment_end_date'] < data['assignment_start_date']:
                raise ValueError("End Date must be greater than Start Date.")
        result = self.requests.\
            put('{}/project_candidate'.format(str(self.platform_url)),
                             data=json.dumps(data), headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            return_data = result.json()
            return_data['data'] = return_data['results']
            del return_data['results']
            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'endpoint': 'update_a_project_employee',
                    'data': data
                }
            }
            self.logger.log_metrics(logging_payload)
            return return_data
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        else:
            return {
                'response': False,
                'message': 'Unable to update Project',
                'status_code': result.status_code
            }
