"""welcome_email_controller module"""

import json


class WelcomeEmailController:
    """This is a class for welcome email controller."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_mail_url = app.config['PLATFORM_MAIL_URL']

    def welcome_email(self, payload, headers):
        """Returns the welcome email results"""
        merge_vars = [{'content': 'Pathfinder', 'name': 'app_name'}]
        payload['merge_vars'] = merge_vars
        results = self.requests.post\
            (str(self.platform_mail_url),data=json.dumps(payload), headers=headers, allow_redirects=True)
        if results.status_code == 202:
            return_results = results.json()
            del return_results['response']
            return_results['response'] = True
            return return_results
        return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
