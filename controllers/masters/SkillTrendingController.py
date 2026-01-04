

from utils.status import Status


class SkillTrendingController:

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def get_skill_trending(self, skill, headers):
        results = self.requests.get('{}/skill_trends/{}'.format(str(self.platform_url), skill), headers=headers
                                    , allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return_results['response'] = True
            if return_results['results'].get('trends', False) is not False:
                if len(return_results['results']['trends']) > 0:
                    return_results['trend'] = return_results['results']['trends'][0]['trend']
                    return_results['trending'] = return_results['results']['trends'][0]['trending']
                    del return_results['results']
                    return return_results
                else:
                    return {'response': False, 'message': 'Unable to fetch Skill Trends',
                            'status_code': results.status_code}
            else:
                return {'response': False, 'message': 'Unable to fetch Skill Trends',
                        'status_code': results.status_code}
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        else:
            return {'response': False, 'message': 'Unable to fetch Skill Trends', 'status_code': results.status_code}
