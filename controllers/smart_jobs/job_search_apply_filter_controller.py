"""job_search_apply_filter_controller module"""

from utils.status import Status
from utils.logging_service import EventLoggingService
from controllers.policy_config.policy_config_controller import PolicyConfigController
import json
import uuid

class JobSearchApplyFilterController:
    """This is a class for job controller."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def search_for_jobs_apply_filter(self, payload, headers):
        """Returns results for job_search_apply_filter"""
        filters = payload.get('smart_job_filters', [])
        filters.extend(payload.get('standard_filters', []))

        headers = {"USER-ACCESS-TOKEN": headers['User-Access-Token'], "TENANT-ID": headers['Tenant-Id'], "CLIENT-ID":headers['Client-Id']}
        results = self.requests.post\
            ('{}/job_search_apply_filters'.format(str(self.platform_url)), data=json.dumps(payload),
                                     headers={**self.headers, **headers}, allow_redirects=True)
        try:
            return_results = results.json()
        except:
            return_results = {}
        if not isinstance(return_results.get('results'),dict):
            total_results_count = 0
            ds_recommendation = "n/a"
            ds_recommended_jobs_count = 0
        else:
            total_results_count = return_results['results'].get('total_results_count', 0)
            ds_recommendation = return_results['results'].get('ds_recommendation_enabled')
            ds_recommended_jobs_count = return_results['results'].get('ds_recommended_jobs_count')
        logging_payload = {
            'client_id': headers.get('TENANT-ID'),
            'app_id': self.app_id,
            'product_id': self.product_id,
            'log_type': 'api_transaction',
            'data': {
                'event': 'demand_recommendation',
                'endpoint': 'demand_recommendation_info',
                'candidate_id': payload['candidate_id'],
                'recommended_jobs_count': ds_recommended_jobs_count,
                'total_jobs_count': total_results_count,
                'query': payload.get('query', None),
                'filters': filters,
                'sorted_by': payload.get('smart_job_sorting', None),
                'ds_recommendation': ds_recommendation,
                'location': payload.get('location', None),
                'page_no': payload.get('pg_no', None)
            }
        }

        if results.status_code == Status.HTTP_200_OK:
            if return_results.get("results",{}).get('response'):
                record_start = 0
                record_end = 19
                recommended_ids = []
                for index,job_results in enumerate(return_results["results"]["results"]):
                    job_results["policy_responses"] = job_results['messages']
                    del job_results['messages']
                    recommended_ids.append({'job_id': job_results.get('job_id'), 'ui_display_rank': index + 1,
                                            'smart_job_rank': job_results.get('smart_jobs_features', {}).get('rank')})

                # final_result = return_results
                final_results = {"response": True, 'results': return_results["results"]['results']}
                final_results['total_results_count'] = return_results["results"]['total_results_count']
                final_results['smart_jobs'] = return_results["results"]['smart_jobs']

                # Event logging on successful fetch
                logging_payload['data']['recommended_job_ids'] = recommended_ids
                event_id = str(uuid.uuid4())
                logging_payload['data']['event_id'] = event_id
                EventLoggingService().push_data(logging_payload)
                final_results['event_loger'] = {'event_id': event_id}
                return final_results

            # Event logging on empty fetch
            logging_payload['data']['recommended_job_ids'] = []
            EventLoggingService().push_data(logging_payload)
            return {'response': False, 'message': return_results['results']['message'], 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': results.status_code}
        else:
            # Event logging on empty fetch
            logging_payload['data']['recommended_job_ids'] = []
            EventLoggingService().push_data(logging_payload)
            return {'response': False, 'message': 'No Jobs Found', 'status_code': results.status_code}

    def check_job_status(self, status, policy_status):
        if status == 'available' and policy_status is True:
            return True
        elif status == 'interested' and policy_status is True:
            return False
        elif status == 'applied' and policy_status is True:
            return False
        elif policy_status is False:
            return False
