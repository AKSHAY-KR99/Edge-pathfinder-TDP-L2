import json


class SSOController:

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.service_url = app.config['SSO_SERVICE_BASE_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']

    def login(self, headers, payload):
        print("Login request on L2")
        response = self.requests.post(f"{str(self.service_url)}/login", json=payload, headers={**self.headers, **headers},
                                     allow_redirects=True)
        return json.loads(response.content), eval(str(response.status_code))

    def callback(self, headers,args=None):
        print("Callback request on L2")
        url = f"{str(self.service_url)}/callback"
        if args:
            url = f"{url}?{args}"
        response = self.requests.get(url=url,
                                     headers={**self.headers, **headers},
                                     allow_redirects=True)
        return json.loads(response.content), eval(str(response.status_code))

    def user_info(self, headers):
        print("Userinfo request on L2")
        response = self.requests.get(f"{str(self.service_url)}/user-info", headers={**self.headers, **headers},
                                     allow_redirects=True)
        return json.loads(response.content), eval(str(response.status_code))

    def logout(self, headers,payload):
        print("User logout request on L2")
        response = self.requests.post(f"{str(self.service_url)}/logout", json=payload,
                                      headers={**self.headers, **headers},
                                      allow_redirects=True)
        return json.loads(response.content), eval(str(response.status_code))

    def refresh_token(self, headers,payload):
        print("User token refresh request on L2")
        response = self.requests.post(f"{str(self.service_url)}/refresh", json=payload,
                                      headers={**self.headers, **headers},
                                      allow_redirects=True)
        return json.loads(response.content), eval(str(response.status_code))


