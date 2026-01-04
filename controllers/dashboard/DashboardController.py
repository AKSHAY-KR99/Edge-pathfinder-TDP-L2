"""profile_analysis module"""
from utils.status import Status


class DashboardController:
    """
        This is a class for career path recommendation.
        """

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']

    def fetch_profile_analysis(self, headers, query_params):
        results = self.requests.get \
            ('{}/dashboard/profile_analysis?{}'.format(str(self.platform_url), query_params), headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results['results']
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_profile_strength(self, headers, query_params):
        results = self.requests.get \
            ('{}/dashboard/profile_strength?{}'.format(str(self.platform_url), query_params), headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results['results']
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_organisation(self, headers, query_params):
        results = self.requests.get \
            ('{}/dashboard/profile_strength?{}'.format(str(self.platform_url), query_params), headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results['results']
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_organisational_preference_candidates(self, headers, query_params, entity, preference_name):
        results = self.requests.get \
            ('{}/dashboard/{}/org_preference/{}?{}'.format(str(self.platform_url), entity, preference_name, query_params), headers=headers,
             allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results['results']
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_trending_skills(self, headers, query_params):
        results = self.requests.get \
            ('{}/dashboard/trending_skills?{}'.format(
                str(self.platform_url), query_params),
                headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            top_skills = 6
            top_trending_skills = {k: return_results['results']['trending_skills'][k] for k in list(return_results['results']['trending_skills'].keys())[:top_skills]}
            top_de_trending_skills = {k: return_results['results']['de_trending_skills'][k] for k in
                                   list(return_results['results']['de_trending_skills'].keys())[:top_skills]}
            top_trending_de_trending_skills = {
                "top_trending_skills": top_trending_skills,
                "top_de_trending_skills": top_de_trending_skills
            }
            return top_trending_de_trending_skills
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_trending_skills_candidates(self, skill_name, headers, query_params):
        results = self.requests.get(
            "{}/dashboard/trending_skills/{}?{}".format(
                str(self.platform_url), skill_name, query_params),
            headers=headers, allow_redirects=True
        )
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results['results']
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }
    def fetch_organisation_preferences(self, headers, query_params):
        preference_list = [ "roles","titles", "skills", "functions", "locations", "accounts"]
        response_dict = dict()
        for preference in preference_list:
            results = self.requests.get('{}/dashboard/{}/org_preference?{}'.format(
                str(self.platform_url), str(preference), query_params),
                 headers=headers, allow_redirects=True)
            if results.status_code == Status.HTTP_200_OK:
                return_results = results.json()
                response_dict[preference] = return_results['results']
            elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
                return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
            elif results.status_code == Status.HTTP_400_BAD_REQUEST:
                return_results = results.json()
                return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
            else:
                return_results = results.json()
                return {
                    'response': False,
                    'message': return_results['message'],
                    'status_code': results.status_code
                }
        return response_dict

    def fetch_indemand_skill_specializations(self, headers, query_params):
        results = self.requests.get('{}/dashboard/in_demand_skills_specialization?{}'.format(
            str(self.platform_url), query_params),
            headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }
        return return_results['results']

    def fetch_candidate_skills_specialization_lists(self, headers, query_params):
        results = self.requests.get('{}/dashboard/interested_specializations?{}'.format(
            str(self.platform_url), query_params),
            headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }
        return return_results['results']

    def fetch_smart_jobs(self, headers, query_params):
        results = self.requests.get('{}/dashboard/smart_jobs?{}'.format(
            str(self.platform_url), query_params),
            headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }
        return return_results['results']

    def fetch_career_pathways(self, headers,query_params):
        results = self.requests.get('{}/dashboard/career-path/choosen?{}'.format(
            str(self.platform_url), query_params),
            headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }
        return return_results['results']

    def fetch_new_career_path(self, headers, query_params):
        results = self.requests.get('{}/dashboard/new_career_path?{}'.format(
            str(self.platform_url), query_params),
            headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }
        return return_results['results']

    def fetch_selected_career_path(self, headers, query_params):
        results = self.requests.get('{}/dashboard/selected_career_path?{}'.format(
            str(self.platform_url), query_params),
            headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }
        return return_results['results']

    def fetch_in_demand_skills_candidates(self,headers, query_params):
        results = self.requests.get(
            "{}/dashboard/in_demand_skills_specialization?{}".format(
                str(self.platform_url), query_params),
            headers=headers, allow_redirects=True
        )
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results['results']
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_interested_specialization_candidates(self,headers,query_params):
        results = self.requests.get(
            "{}/dashboard/interested_specializations?{}".format(
                str(self.platform_url), query_params ),
            headers=headers, allow_redirects=True
        )
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results['results']
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_organisational_entity_preference_candidates(self,  headers, query_params, entity):
        results = self.requests.get \
            ('{}/dashboard/{}/org_preference?{}'.format(str(self.platform_url), entity,
                                                           query_params), headers=headers,
             allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results['results']
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_in_demand_skills_user_interest_details(self,  headers, query_params):
        results = self.requests.get \
            ('{}/dashboard/in_demand_skills_user_interest?{}'.format(str(self.platform_url),
                                                           query_params), headers=headers,
             allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results['results']
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_new_specializations(self, headers, query_params, payload={}):
        results = self.requests.post \
            ('{}/dashboard/new_specializations'.format(str(self.platform_url)),
            params=query_params, json=payload, headers=headers, allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results['results']
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_selected_career_path_details(self, headers, query_params):
        results = self.requests.get \
            ('{}/dashboard/selected_career_path?{}'.format(str(self.platform_url),
                                                          query_params), headers=headers,
             allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_choosen_career_path_details(self, headers, query_params):
        results = self.requests.get \
            ('{}/dashboard/career-path/choosen?{}'.format(str(self.platform_url),
                                                          query_params), headers=headers,
             allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_smart_jobs_details(self, headers, query_params):
        results = self.requests.get \
            ('{}/dashboard/smart_jobs_details?{}'.format(str(self.platform_url),
                                                          query_params), headers=headers,
             allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_new_career_path_details(self, headers, query_params):
        results = self.requests.get \
            ('{}/dashboard/new_career_path?{}'.format(str(self.platform_url),
                                                          query_params), headers=headers,
             allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_smart_jobs_applied_details(self, headers, query_params):
        results = self.requests.get \
            ('{}/dashboard/smart_jobs_applied_details?{}'.format(str(self.platform_url),
                                                          query_params), headers=headers,
             allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_total_filled_smart_jobs_details(self, headers, query_params):
        results = self.requests.get \
            ('{}/dashboard/filled_smart_jobs_details?{}'.format(str(self.platform_url),
                                                          query_params), headers=headers,
             allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_hot_smart_jobs_details(self, headers, query_params):
        results = self.requests.get \
            ('{}/dashboard/hot_smart_jobs_details?{}'.format(str(self.platform_url),
                                                          query_params), headers=headers,
             allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

    def fetch_top_trending_de_trending_skills(self, headers,query_params):
        results = self.requests.get \
            ('{}/dashboard/trending_skills?{}'.format(str(self.platform_url),
                                                          query_params), headers=headers,
             allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            return return_results
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        elif results.status_code == Status.HTTP_400_BAD_REQUEST:
            return_results = results.json()
            return {'response': False, 'message': return_results['message'], 'status_code': results.status_code}
        else:
            return_results = results.json()
            return {
                'response': False,
                'message': return_results['message'],
                'status_code': results.status_code
            }

