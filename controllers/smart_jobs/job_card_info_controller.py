import json
from utils.logging_service import EventLoggingService

class JobCardInfoController:
    def __init__(self):
        from app import app
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def job_card_info(self, payload,headers):
        logging_payload = {
            'client_id': headers.get("Tenant-Id"),
            'app_id': self.app_id,
            'product_id': self.product_id,
            'log_type': 'api_transaction',
            'data': {
                'event': 'demand_click',
                'endpoint': 'demand_click_info',
                'candidate_id': payload.get('candidate_id'),
                'job_id': payload.get('job_id'),
                'filters': payload.get('filters',None),
                'query': payload.get('query', None),
                'sorted_by': payload.get('sorted_logic',None),
                'ui_display_rank': payload.get('rank_index', None),
                'smart_job_rank': payload.get('smart_job_rank_index'),
                'click': payload.get('click', None),
                'apply_flag': payload.get('apply_flag', None),
                'like_flag': payload.get('like_flag', None),
                'dislike_flag': payload.get('dislike_flag', None),
                'bookmark_flag': payload.get('bookmark_flag', None),
                'location': payload.get('location', None),
                'page_no': payload.get('pg_no', None),
                'job_meta_data': payload.get('job_meta_data',{}),
                'job_feedback': payload.get('job_feedback',{}),
                'event_id': payload.get('event_id')
            }
        }
        try:
            EventLoggingService().push_data(logging_payload)
            return {'response': True}

        except BaseException as e:
            print(e)
            return {'response': False}