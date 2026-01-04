"""education_controller module"""


import json

from utils.status import Status


class Education:
    """This is a class for education."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def get_employee_education_by_id(self, candidate_id, headers):
        """returns employee_education by candidate_id"""
        result = self.requests.get\
            ('{}/education/{}'.format(str(self.platform_url), candidate_id), headers=headers, allow_redirects=True)
        formatted_response = dict()
        if result.status_code == Status.HTTP_200_OK:
            education_data = result.json()
            formatted_education_data = []
            for cert in education_data['results']:
                formatted_education_data.append(cert)
            formatted_response['response'] = True
            formatted_response['data'] = formatted_education_data
            formatted_response['status'] = result.status_code
            return formatted_response
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        return {'response': False, 'message': 'Unable to fetch Education Details', 'status_code': result.status_code}

    def save_new_education(self, data, headers):
        """" method for save_new_education"""
        result = self.requests.post\
            ('{}/education'.format(str(self.platform_url)), data=json.dumps(data),
                                    headers={**self.headers, **headers}, allow_redirects=True)
        if result.json()['response'] == 'success':
            return_result = result.json()
            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'endpoint': 'save_new_education',
                    'data': data
                }
            }
            self.logger.log_metrics(logging_payload)
            if return_result['response'] == 'success':
                if result.status_code == Status.HTTP_201_CREATED:
                    return {'response': True, 'data': return_result['results'], 'status_code': Status.HTTP_201_CREATED,
                            "message": "Education details added successfully."}
                elif result.status_code == Status.HTTP_200_OK:
                    return {'response': True, 'data': return_result['results'], 'status_code': Status.HTTP_200_OK,
                            "message": "Education details updated successfully."}
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            result_data = result.json()
            return {'response': False, 'message': result_data['message'], 'status_code': result.status_code}
        else:
            return {
                'response': False,
                'message': 'Unable to add Education Details',
                'status_code': result.status_code
            }

    def update_education(self, data, headers):
        """PUT method for update_education"""
        result = self.requests.put\
            ('{}/education'.format(str(self.platform_url)), data=json.dumps(data),
                                   headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_200_OK:
            result_data = result.json()
            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'endpoint': 'update_education',
                    'data': data
                }
            }
            self.logger.log_metrics(logging_payload)
            return {'response': True, "message": "Education details updated successfully.",
                    "data": result_data['results'], 'status_code' : Status.HTTP_200_OK}
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            result_data = result.json()
            return {'response': False, 'message': result_data['message'], 'status_code': result.status_code}
        else:
            return {
                'response': False,
                'message': 'Unable to update Education Details',
                'status_code': result.status_code
            }

    def delete_education(self, education_id, headers):
        result = self.requests.delete('{}/education/{}'.format(str(self.platform_url), education_id), headers=headers
                                      , allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            logging_payload = {
                'client_id': self.client_id,
                'app_id': self.app_id,
                'product_id': self.product_id,
                'log_type': 'api_transaction',
                'storage': 'ds',
                'data': {
                    'endpoint': 'delete_education',
                    'data': education_id
                }
            }
            self.logger.log_metrics(logging_payload)
            return result.json()
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        else:
            return {'response': 'failure', 'message': 'Unable to Delete Education'}
