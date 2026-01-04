from controllers.send_email.email_controller import E_MailController
import json
import base64
from itsdangerous import URLSafeSerializer

from utils.status import Status


class ForgotPasswordController:

    def __init__(self):
        from app import app, forgot_password_info
        self.requests = app.config['REQUESTS'].req
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.forgot_password_info = forgot_password_info
        self.tenant_access_control = app.config['TENANT_ACCESS_CONTROL']
        self.auth_url = app.config['PLATFORM_AUTH_URL']

    def forgot_password(self, payload, headers):
        send_email_notification = E_MailController()
        token_generation = self.requests.post("{}/forgot_password".format(str(self.auth_url)), data=json.dumps(payload),
                                              headers={**self.headers,**headers}, allow_redirects=True)

        if token_generation.status_code == Status.HTTP_200_OK:
            result = token_generation.json()
            received_token = result['access_token']
            candidate_id = result['candidate_id']
            tenant_id = result['tenant_id']
            urlSafeEncoded_token = base64.urlsafe_b64encode(received_token.encode("utf-8"))
            urlSafeEncoded_str = str(urlSafeEncoded_token, "utf-8")
            auth_s = URLSafeSerializer("secret key", "auth")
            token = auth_s.dumps({"token": urlSafeEncoded_str})
            print(token)
        else:
            result = token_generation.json()
            return result
        forgot_password_page_url = self.tenant_access_control[tenant_id]['pathfinder_url']
        forgot_password_link = "{}/{}/{}/{}".format(forgot_password_page_url, tenant_id, candidate_id, token)
        body = self.forgot_password_info["forgot_password_body"].format(
                    forgot_password_link)

        mail_payload = {
            "from_email": "",
            "from_name": 'Pathfinder password recovery',
            "subject": "Reset your Pathfinder password",
            "body": body,
            "recipients": payload['email_id']
        }
        mail_response = send_email_notification.send_mail(mail_payload)
        return mail_response

    def verify_token(self, payload):
        auth_s = URLSafeSerializer("secret key", "auth")
        data = auth_s.loads(payload["token"])
        decodedBytes = base64.urlsafe_b64decode(data["token"])
        recieved_token = str(decodedBytes, "utf-8")
        payload['token'] = recieved_token
        result = self.requests.post("{}/forgot_password/verify_token".format(self.auth_url),
                                    data=json.dumps(payload),headers=self.headers, allow_redirects=True)
        return result.json()

    def reset_password(self, payload):
        result = self.requests.post("{}/reset_password".format(self.auth_url),
                                    data=json.dumps(payload), headers=self.headers, allow_redirects=True)
        return result.json()





