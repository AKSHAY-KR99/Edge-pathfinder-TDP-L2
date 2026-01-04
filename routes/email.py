"""career_progression module"""


from flask import request
from flask_restful import Resource
from controllers.send_email.teaser_email_controller import TeaserEmailController
from controllers.send_email.onboarding_email_controller import OnboardingEmailController
from controllers.send_email.welcome_email_controller import WelcomeEmailController


class TeaserEmailer(Resource):
    """This is a class for teaser emailer."""

    def post(self):
        """POST method for teaser mail"""
        send_teaser_email = TeaserEmailController()
        results = send_teaser_email.teaser_email(request.get_json(), request.headers)
        if results['response']:
            return results, 200
        if results['status_code'] == 401:
            return results, 401
        return results, 202


class OnboardingEmailer(Resource):
    """This is a class for onboarding emailer."""

    def post(self):
        """POST method for onboarding emailer"""
        send_onboarding_email = OnboardingEmailController()
        results = send_onboarding_email.onboarding_email(request.get_json(), request.headers)
        if results['response']:
            return results, 200
        if results['status_code'] == 401:
            return results, 401
        return results, 202


class WelcomeEmailer(Resource):
    """This is a class for welcome emailer."""

    def post(self):
        """POST method for welcome mail"""
        send_welcome_email = WelcomeEmailController()
        results = send_welcome_email.welcome_email(request.get_json(), request.headers)
        if results['response']:
            return results, 200
        if results['status_code'] == 401:
            return results, 401
        return results, 202
