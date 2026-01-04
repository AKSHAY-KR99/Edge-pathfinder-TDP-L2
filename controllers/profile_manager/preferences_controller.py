""" preferences_controller"""

import json
import requests

from utils.status import Status


class PreferencesController:
    """ This is a class for employee preference_Controller."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']

    def get_preferences_details_by_id(self, candidate_id, headers):
        """ GET Method for employeee preference_details."""
        result = self.requests.\
            get('{}/preferences/{}'.format(str(self.platform_url), candidate_id), headers=headers, allow_redirects=True)
        if result.status_code == Status.HTTP_200_OK:
            preferences_url_data = result.json()
            formatted_preferences_url_data = []
            temp = {}
            for data in preferences_url_data['results']:
                temp['preferences_id'] = data['preferences_id']
                temp['candidate_id'] = data['candidate_id']
                temp['accounts'] = data['accounts']
                temp['functions'] = data['functions']
                temp['grades'] = data['grades']
                temp['locations'] = data['locations']
                temp['managers'] = data['managers']
                temp['skills'] = data['skills']
                temp['roles'] = data['roles']
                temp['titles'] = data['titles']
                temp['preference_set'] = data['preference_set']
                temp['message'] = data.get('message')
                formatted_preferences_url_data.append(temp)
            return formatted_preferences_url_data
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        else:
            return {'response': False, 'message': 'Unable to fetch Preferences', 'status_code': result.status_code}

    def save_new_preferences(self, data, headers):
        """ POST Method for new employee preferences."""
        result = self.requests.post\
            ('{}/preferences'.format(self.platform_url), data=json.dumps(data),
                                             headers={**self.headers, **headers}, allow_redirects=True)
        if result.status_code == Status.HTTP_201_CREATED:
            return {'response': True}
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        elif result.status_code == Status.HTTP_400_BAD_REQUEST:
            return {'response': False, 'message': 'Bad Request', 'status_code': result.status_code}
        else:
            return {
                'response': False,
                'message': 'Unable add Preferences',
                'status_code': result.status_code
            }
