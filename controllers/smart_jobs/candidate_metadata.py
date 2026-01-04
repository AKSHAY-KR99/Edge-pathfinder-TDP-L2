"""bookmarks_controller module"""

import json

from utils.status import Status


class CandidateMetaDataController:
    """This is a class for bookmark controller."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.platform_url = app.config['PLATFORM_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.tenant_access_control = app.config['TENANT_ACCESS_CONTROL']

    def candidate_metadata(self, candidate_id, headers, job_id=''):
        """method for get bookmarks_job"""
        policy_candidate_payload = self.requests.get \
            ('{}/candidate_metadata/{}?job_id={}'.format(str(self.platform_url),
                                               candidate_id, job_id), headers=headers, allow_redirects=True)
        print(policy_candidate_payload, flush=True)
        if policy_candidate_payload.status_code == Status.HTTP_200_OK:
            policy_candidate_payload = policy_candidate_payload.json()
            policy_candidate_payload['results']['reject_reasons'] = self.tenant_access_control[headers['Tenant-Id']]['reject_reasons']
            return {
                'response': True,
                'result': policy_candidate_payload['results']}

        else:
            return {
                'response': False,
                'message': 'Unable to fetch candidate metadata'
            }
