"""fetch_filters_controller module"""

from utils.status import Status


class FetchFiltersController:
    """This is a class for fetch filters controller. """

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']

    def fetch_filters_for_display(self, candidate_id, app_id, headers):
        """method for fetch_filters_for_display"""
        headers = {"USER-ACCESS-TOKEN": headers['User-Access-Token'], "TENANT-ID": headers['Tenant-Id'], "CLIENT-ID":headers['Client-Id']}
        results = self.requests.get\
            ('{}/filters/{}/{}'.format(str(self.platform_url), candidate_id, app_id), headers={**self.headers, **headers},
                                                                                                allow_redirects=True)
        if results.status_code == Status.HTTP_200_OK:
            return_results = results.json()
            standard_filters = []
            smart_job_filters = []
            smart_job_sorting_options = []
            response = {
                'response': True,
                'smart_jobs': False
            }
            for filter in return_results['results']:
                if filter['filter_category'] == 'standard_filters':
                    if headers['TENANT-ID'] == "pathfinder-hcl":
                        if filter['filter_id'] in ["job_family", "hiring_manager"]:
                            pass
                        else:
                            if filter["filter_id"] == "job_title":
                                standard_filters.insert(2, filter)
                            else:
                                standard_filters.append(filter)
                    else:
                        if filter["filter_id"] == "job_title":
                            standard_filters.insert(2, filter)
                        else:
                            standard_filters.append(filter)
                if filter['filter_category'] == 'smart_job_filters':
                    smart_job_filters.append(filter)
                if filter['filter_category'] == 'smart_job_sorting_options':
                    if filter['filter_id'] not in ["apply_date"]:
                        if filter['filter_id'] == "preferences":
                            filter["filter_id"] = "open_positions"
                        smart_job_sorting_options.append(filter['filter_id'])

            if len(smart_job_sorting_options) > 0 or len(smart_job_filters) > 0:
                response['smart_jobs'] = True
            response['smart_job_filters'] = smart_job_filters
            response['standard_filters'] = standard_filters
            response['smart_job_sorting_options'] = smart_job_sorting_options
            return response
        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}
        return {'response': False, 'message': 'No Filters Configured.'
                                              ' Please contact Pathfinder Admin', 'status_code': results.status_code}
