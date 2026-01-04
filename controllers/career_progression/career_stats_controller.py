from utils.status import Status


class CareerStatsController:

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_career_stats(self, candidate_id, role_id, headers):
        result = self.requests.get(
            '{}/fetch_career_stats/{}/{}'.format(
                str(self.platform_url),
                candidate_id,
                role_id
            ),
            headers=headers, allow_redirects=True
        )

        if result.status_code == Status.HTTP_200_OK:
            return_result = result.json()
            return return_result
        elif result.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': result.status_code}
        return {'response': False, 'message': 'Unable to fetch Career Stats', 'status_code': result.status_code}
