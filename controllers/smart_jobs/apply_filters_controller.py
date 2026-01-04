"""apply_filters_controller module"""

from utils.status import Status

from controllers.policy_config.policy_config_controller import PolicyConfigController
import json


class ApplyFiltersController:
    """This is a class for apply filters controller."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def apply_filters_on_recommendations(self, payload, headers):
        """Returns the apply filters on recommendations"""
        check_eligible = False
        if payload.get('smart_job_filters', False) is not False:
            for filter in payload['smart_job_filters']:
                if filter['filter_id'] == 'smart_job_eligible' and filter['value'] == 'Y':
                    check_eligible = True
        headers = {"USER-ACCESS-TOKEN": headers['User-Access-Token'], "TENANT-ID": headers['Tenant-Id'], "CLIENT-ID":headers['Client-Id']}
        result = self.requests.post(
            '{}/apply_filters'.format(str(self.platform_url)),
            data=json.dumps(payload), headers={**self.headers, **headers}, allow_redirects=True
        )
        if result.status_code == Status.HTTP_200_OK:
            return_results = result.json()

            if return_results['response']:
                record_start = 0
                record_end = 19
                if payload.get('pg_no', False) is not False:
                    if payload['pg_no'] != 1:
                        record_end = payload['pg_no'] * 20
                        record_start = (record_end - 20)
                    else:
                        record_end = 19
                        record_start = 0

                final_results = {"response": True, 'results': return_results['results'][record_start:record_end]}
                final_results['total_results_count'] = len(final_results['results'])
                final_results['smart_jobs'] = return_results['smart_jobs']
                for i in final_results['results']:
                    i['policy_responses'] = i.pop('messages')
                if final_results['total_results_count'] > 0:
                    logging_payload = {
                        'client_id': self.client_id,
                        'app_id': self.app_id,
                        'product_id': self.product_id,
                        'log_type': 'api_transaction',
                        'storage': 'ds',
                        'data': {
                            'candidate_id': payload['candidate_id'],
                            'endpoint': 'apply_filters',
                            'smart_job_filters': payload['smart_job_filters'],
                            'smart_job_sorting': payload['smart_job_sorting'],
                            'standard_filters': payload['standard_filters'],
                            'results_count': final_results['total_results_count'],
                            'rank_info': payload.get('rank_info', None),
                            'feedback_info': payload.get('feedback_info', None)
                        }
                    }
                    self.logger.log_metrics(logging_payload)
                    return final_results
                else:
                    return {'response': False, 'message': 'No Job Recommendations Found', 'status_code': result.status_code}
            return {'response': False, 'message': 'No Job Recommendations Found', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        return {'response': False, 'message': 'No Job Recommendations Found', 'status_code': result.status_code}

    def check_job_status(self, status, policy_status):
        if status == 'available' and policy_status is True:
            return True
        elif status == 'interested' and policy_status is True:
            return False
        elif status == 'applied' and policy_status is True:
            return False
        elif policy_status is False:
            return False

    def get_all_result_suggestion(self, headers, payload):
        try:
            url = '{}/result_filters'.format(str(self.platform_url))
            response = self.requests.post(url, headers=headers, data=json.dumps(payload))

            if response.status_code == 200:
                return response.json()
            elif response.status_code == Status.HTTP_401_UNAUTHORIZED:
                return {'response': False, 'message': 'Session has expired', 'status_code': response.status_code}
            else:
                return {'response': False, 'message': 'Unable to fetch data', 'status_code': response.status_code}
        except Exception as e:
            return {'response': False, 'message': 'Internal Server Error - suggestion filter failed', 'status_code': 500}
