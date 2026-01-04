"""data sharing controller module"""
import json

from utils.status import Status


class DataSharingController:
    """class for data sharing controller"""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_data_through_graphql(self, headers, table_name, payload):
        request_url = '{}/data_sharing/{}'.format(str(self.platform_url), table_name)
        results = self.requests.post(request_url, data=json.dumps(payload),
                                     headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            del return_results['response']
            return_results['response'] = True
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Unauthorized User', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_202_ACCEPTED:
            return {'response': False, 'message': results.json()['msg'], 'status_code': results.status_code}
        return {'response': False, 'message': 'Something went wrong', 'status_code': results.status_code}
