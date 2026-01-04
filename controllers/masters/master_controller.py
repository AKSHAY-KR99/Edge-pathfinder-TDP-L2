"""master_controller module"""

from utils.status import Status


class MasterController:
    """class for master controller"""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_MASTERS_URL']

    def get_all_master_controller_api(self, auto_suggest_from_l1, search_string, headers):
        """returns all master controller api"""
        result = eval("(self.requests.get('{}/{}/{}'."
                      "format(str(self.platform_url), auto_suggest_from_l1, "
                      "search_string), headers=headers, allow_redirects=True))")
        if result.status_code == Status.HTTP_200_OK:
            return result.json()
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        else:
            return {'response': False, 'message': 'Unable to fetch data', 'status_code': result.status_code}




