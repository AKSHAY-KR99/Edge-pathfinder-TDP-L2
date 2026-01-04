from flask import request

from utils.status import Status
from flask_restful import Resource
from marshmallow import ValidationError

from controllers.authentication.authentication_controller import AuthenticationController
from controllers.authentication.forgot_password_controller import ForgotPasswordController
from controllers.authentication.sso_controller import SSOController
from services.schema_validations import auth_validations


class Authentication(Resource):

    def post(self):
        try:
            schema = auth_validations.AuthenticateSchema()
            payload = schema.load(request.get_json())
        except ValidationError as err:
            return {'response': 'failure', 'message': err.messages}, Status.HTTP_400_BAD_REQUEST
        auth = AuthenticationController()
        result = auth.authenticate(payload, request.headers)
        if result['response'] is False:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_200_OK


class HealthCheck(Resource):
    def get(self):
        return dict(results="No data found", message='Operation successful', code=2000, success=True), 200


class ForgotPassword(Resource):
    def post(self):
        forgot_password_contoller = ForgotPasswordController()
        result = forgot_password_contoller.forgot_password(request.get_json(), request.headers)
        return result


class ForgotPasswordVerifyToken(Resource):
    def post(self):
        forgot_password_contoller = ForgotPasswordController()
        result = forgot_password_contoller.verify_token(request.get_json())
        if result['response'] is False:
            return result, Status.HTTP_401_UNAUTHORIZED
        return result, Status.HTTP_200_OK


class ResetPassword(Resource):
    def post(self):
        forgot_password_contoller = ForgotPasswordController()
        result = forgot_password_contoller.reset_password(request.get_json())
        if result['response'] is False:
            return result, Status.HTTP_202_ACCEPTED
        return result, Status.HTTP_201_CREATED


class SSOLogin(Resource):
    """
    A class to handle SSO (Login).

    Triggers SSO_service API for login url. The respective API is triggered from UI.
    Parameters
    ------------
    email    : str (optional)
                    body param for user email
    platform    : str (mandatory)
                    body param for app name (pathfinder,recruit etc..)

    """
    def post(self):
        sso = SSOController()
        result, status_code = sso.login(request.headers, request.get_json())
        return result, status_code


class SSOCallback(Resource):
    """
    A class to handle callback.

    Triggers SSO_service API for access_token and id_token. The respective API is triggered from UI.
    Parameters
    ------------
    code   : str (mandatory)
        authentication code returned by Auth0

    """
    def get(self):
        sso = SSOController()
        result, status_code = sso.callback(request.headers, request.url.split('?', 1)[-1])
        return result, status_code


class SSOUserInfo(Resource):
    """
    A class to fetch back user details.

    Triggers SSO_service API for user details provided by Auth0. The respective API is triggered from UI.
    Parameters
    ------------
    "USER-ACCESS-TOKEN"   : str (mandatory)
         jwt access token(header) returned by SSO service

    """
    def get(self):
        sso = SSOController()
        result, status_code = sso.user_info(request.headers)
        return result, status_code


class SSOLogout(Resource):
    """
    A class to handle SSO (Logout).

    Triggers SSO_service API for session logout
    Parameters
    ------------
    email    : str (optional)
                    body param for user email
    platform    : str (mandatory)
                    body param for app name (pathfinder,recruit etc..)
    USER-REFRESH-TOKEN : bearer token (mandatory)
         jwt refresh token(header) returned by SSO service
    """
    def post(self):
        sso = SSOController()
        result, status_code = sso.logout(request.headers, request.get_json())
        return result, status_code

class RefreshSSOToken(Resource):
    """
    A class to handle SSO token refresh.

    Triggers SSO_service API for refresh tokens
    Parameters
    ------------
    email    : str (optional)
                    body param for user email
    platform    : str (mandatory)
                    body param for app name (pathfinder,recruit etc..)
    USER-REFRESH-TOKEN : bearer token (mandatory)
         jwt refresh token(header) returned by SSO service

    """
    def post(self):
        sso = SSOController()
        result, status_code = sso.refresh_token(request.headers, request.get_json())
        return result, status_code