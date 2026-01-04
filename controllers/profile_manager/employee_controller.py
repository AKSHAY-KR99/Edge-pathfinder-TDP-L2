"""employee_controller module"""

import json
from datetime import datetime

from utils.status import Status


class EmployeeController:
    """This is a class for employee."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.tenant_access_control = app.config['TENANT_ACCESS_CONTROL']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def get_employee_by_id(self, candidate_id, headers):
        """returns employee by id"""
        result = self.requests.get\
            ('{}/candidate/{}'.format(str(self.platform_url), candidate_id), headers=headers, allow_redirects=True)
        if result.status_code == Status.HTTP_200_OK:
            employee_data = result.json()
            formatted_employee_data = {}
            for data in employee_data['results']:
                formatted_employee_data['candidate_id'] = data['candidate_id']
                formatted_employee_data['name'] = data['first_name'] + ' ' + data['last_name']
                formatted_employee_data['email'] = data['email']
                formatted_employee_data['title'] = data['title']
                formatted_employee_data['role_name'] = data['role_name']
                formatted_employee_data['date_of_joining'] = datetime.strftime(
                    datetime.strptime(data['date_of_joining'], '%Y-%m-%d'), '%d-%b-%Y')
                formatted_employee_data['subsidiary_id'] = data['subsidiary_id']
                formatted_employee_data['function'] = data['function']
                formatted_employee_data['picture_url'] = data['picture_url']
                formatted_employee_data['resume_url'] = data['resume_url']
                formatted_employee_data['linkedin'] = data['linkedin']
                formatted_employee_data['twitter'] = data['twitter']
                formatted_employee_data['stackoverflow'] = data['stackoverflow']
                formatted_employee_data['github'] = data['github']
                formatted_employee_data['new_user'] = data['new_user']
                formatted_employee_data['grade'] = data['grade']
                formatted_employee_data['sub_grade'] = data['sub_grade']
                formatted_employee_data['city'] = data['city']
                formatted_employee_data['state'] = data['state']
                formatted_employee_data['role_id'] = data['role_id']
                formatted_employee_data['location_id'] = data['location_id']
                formatted_employee_data['grade_id'] = data['grade_id']
                formatted_employee_data['resume_size'] = data['resume_size']
                formatted_employee_data['resume_uploaded_name'] = data['resume_uploaded_name']
                formatted_employee_data['resume_uploaded_date'] = data['resume_uploaded_date']
                formatted_employee_data['response'] = True
                formatted_employee_data['status_code'] = result.status_code
                formatted_employee_data['walkthrough_required'] = data['walkthrough_required']
                formatted_employee_data['tenant_access_control'] = self.tenant_access_control[headers['Tenant-Id']]['features']
                formatted_employee_data['resume_popup'] = True
                formatted_employee_data['cdp_mask'] = data.get('cdp_mask', False)
                if "virtusa" in headers['Tenant-Id']:
                    formatted_employee_data['resume_popup'] = False
            return formatted_employee_data
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        return {'response': False, 'message': 'Unable to fetch Employee Details'}

    def update_an_employee(self, candidate_id, data, headers):
        """PUT method for update an employee"""
        create_get_header = dict(headers)
        get_headers = {
            'APP-ID':  create_get_header['App-Id'],
            'CLIENT-ID': create_get_header['Client-Id'],
            'TENANT-ID': create_get_header['Tenant-Id'],
            'USER-ACCESS-TOKEN': create_get_header['User-Access-Token']
        }
        employee = self.requests.get \
            ('{}/candidate/{}'.format(str(self.platform_url), candidate_id), headers=get_headers, allow_redirects=True)

        if employee.status_code == Status.HTTP_200_OK:
            employee_data = employee.json()['results'][0]
            for key in data:
                if employee_data.get(key, False) is not False \
                        and key != 'date_of_joining' and key != 'name':
                    employee_data[key] = data[key]
                if key == 'name':
                    name = data[key].split(' ')
                    employee_data['first_name'] = name[0]
                    employee_data['last_name'] = name[1]
                elif key == 'date_of_joining':
                    employee_data[key] = datetime.\
                        strftime(datetime.strptime(data[key], '%d-%b-%Y'), '%Y-%m-%d')
                elif key == 'walkthrough_required':
                    employee_data['walkthrough_required'] = data[key]

            del employee_data['id']
            del employee_data['grade']
            del employee_data['city']
            del employee_data['state']
            del employee_data['role_name']
            del employee_data['sub_grade']
            try:
                del employee_data['cdp_mask']
            except KeyError:
                pass
            result = self.requests.put('{}/candidate'.format(str(self.platform_url)),
                                       json=employee_data,
                                       headers=get_headers, allow_redirects=True)
            if result.status_code == Status.HTTP_201_CREATED:
                logging_payload = {
                    'client_id': self.client_id,
                    'app_id': self.app_id,
                    'product_id': self.product_id,
                    'log_type': 'api_transaction',
                    'storage': 'ds',
                    'data': {
                        'endpoint': 'update_an_employee',
                        'data': data
                    }
                }
                self.logger.log_metrics(logging_payload)
                return_data = {'response': True, 'data': data, 'status_code': result.status_code}
                return return_data
            elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
                return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
            elif result.status_code == Status.HTTP_400_BAD_REQUEST:
                return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
            else:
                return {'response': False, 'message': 'Employee not found', 'status_code': employee.status_code}
        elif employee.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': employee.status_code}
        elif employee.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': employee.status_code}
        else:
            return {'response': False, 'message': 'Employee not found', 'status_code': employee.status_code}

    def save_employee_resume(self, candidate_id, resume_url, headers):
        """method for save_employee_resume"""

        employee = self.requests.get\
            ('{}/candidate/{}'.format(str(self.platform_url), candidate_id), allow_redirects=True)
        if employee.status_code == Status.HTTP_200_OK:
            employee_data = employee.json()['results'][0]
            employee_data['resume_url'] = resume_url
            result = self.requests.put('{}/candidate'.format(str(self.platform_url)),
                                       data=json.dumps(employee_data),
                                       headers={**self.headers, **headers}, allow_redirects=True)
            if result.status_code == Status.HTTP_201_CREATED:
                return {'response': True, "message": "Successfully stored the Resume"}
            elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
                return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
            elif result.status_code == Status.HTTP_400_BAD_REQUEST:
                return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
            else:
                return {'response': False, 'message': 'Employee not found', 'status_code': employee.status_code}
        elif employee.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': employee.status_code}
        elif employee.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': employee.status_code}
        else:
            return {'response': False, 'message': 'Employee not found', 'status_code': employee.status_code}
