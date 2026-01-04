import json

from utils.status import Status


class E_MailController:
    """This is a class for mail chimp."""
    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.mail_chimp_url = app.config['MAIL_CHIMP_URL']

    def send_mail(self, payload):
        email_response = self.requests.post \
            ('{}/send_mail'.format(str(self.mail_chimp_url)), data=json.dumps(payload), headers={"Content-Type":"application/json"})
        if email_response.status_code == Status.HTTP_200_OK:
            email_response = email_response.json()
            if email_response[0]["status"] == "sent":
                return {"response": True, "message": "mail sent"}

            else:
                return {"response": False, "message": "mail not sent", "reject_reason": email_response[0]["status"]}
        else:
            email_response = email_response.json()
            return {"response": False, "message": "mail not sent", "reject_reason": email_response[0]["status"]}


