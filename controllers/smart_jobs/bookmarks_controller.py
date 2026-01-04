"""bookmarks_controller module"""

import json

from utils.status import Status

from controllers.policy_config.policy_config_controller import PolicyConfigController


class BookmarksController:
    """This is a class for bookmark controller."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.logger = app.config['LOGGER']
        self.app_id = app.config['LOGGING_APP_ID']
        self.client_id = app.config['LOGGING_CLIENT_ID']
        self.product_id = app.config['LOGGING_PRODUCT_ID']

    def get_bookmarked_jobs(self, candidate_id, headers):
        """method for get bookmarks_job"""
        headers = {"USER-ACCESS-TOKEN": headers['User-Access-Token'], "TENANT-ID": headers['Tenant-Id'], "CLIENT-ID":headers['Client-Id']}
        policy_candidate_payload = self.requests.get \
            ('{}/candidate_metadata/{}'.format(str(self.platform_url),
                                               candidate_id), headers=headers, allow_redirects=True)
        if policy_candidate_payload.status_code == Status.HTTP_200_OK:
            policy_candidate_payload = policy_candidate_payload.json()
        elif policy_candidate_payload.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {
                'response': False,
                'message': 'Session has expired',
                'status_code': policy_candidate_payload.status_code
            }
        else:
            return {
                'response': False,
                'message': 'Unable to fetch candidate metadata',
                'status_code': policy_candidate_payload.status_code
            }
        results = self.requests.get('{}/bookmark/{}'.format(str(self.platform_url), candidate_id), headers=headers
                                    , allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            del return_results['response']
            for job_results in return_results["results"]["results"]:
                job_results["policy_responses"] = job_results['messages']
                del job_results['messages']
            return_results['results']['response'] = True
            return return_results['results']
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        else:
            return {'response': False, 'message': 'No Bookmarks Found', 'status_code': results.status_code}

    def add_bookmark(self, bookmark_payload, headers):
        """method for add bookmarks job"""
        rank_info = bookmark_payload.get('rank_info', None)
        query = bookmark_payload.get('query', None)
        type = bookmark_payload.get('type', None)

        try:
            del bookmark_payload['rank_info']
        except KeyError:
            pass

        try:
            del bookmark_payload['query']
        except KeyError:
            pass

        try:
            del bookmark_payload['type']
        except KeyError:
            pass

        result = self.requests.post\
            ('{}/bookmark'.format(str(self.platform_url)), data=json.dumps(bookmark_payload),
                                    headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            return_result = result.json()
            if return_result['response'] == 'success':
                logging_payload = {
                    'client_id': self.client_id,
                    'app_id': self.app_id,
                    'product_id': self.product_id,
                    'log_type': 'api_transaction',
                    'storage': 'ds',
                    'data': {
                        'candidate_id': bookmark_payload['candidate_id'],
                        'endpoint': 'bookmark_job',
                        'job_id': bookmark_payload['job_id'],
                        'rank_info': rank_info,
                        'query': query,
                        'type': type,
                        'event': 'Jobs: Bookmark'

                    }
                }
                self.logger.log_metrics(logging_payload)
                return_result['response'] = True
                return return_result
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        else:
            return_result = result.json()
            return {'response': False, 'message': return_result['message'], 'status_code': result.status_code}

    def remove_bookmark(self, bookmark_id, headers):
        """method to remove bookmarks job"""
        result = self.requests.delete \
            ('{}/bookmark/{}'.format(str(self.platform_url), bookmark_id),
             headers=headers, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            return_result = result.json()
            if return_result['response'] == 'success':
                return {'response': True}
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        else:
            return {'response': False, 'message': 'Unable to remove bookmark', 'status_code': result.status_code}

    def check_job_status(self, status, policy_status):
        if status == 'available' and policy_status is True:
            return True
        elif status == 'interested' and policy_status is True:
            return False
        elif status == 'applied' and policy_status is True:
            return False
        elif policy_status is False:
            return False
