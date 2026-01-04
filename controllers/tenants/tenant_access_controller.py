import json

from utils.status import Status

class TenantAccessController:
    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.platform_url = app.config['PLATFORM_URL']
        self.tenant_access_control = app.config['TENANT_ACCESS_CONTROL']

    def tenant_access_info(self, headers):
        """Returns tenant access control"""
        results = self.requests.get('{}/tenant_access_control_check'.format(str(self.platform_url)), headers={**self.headers, **headers}, allow_redirects=True)

        tenant_resp = {}
        if results.status_code == Status.HTTP_200_OK:
            tenant_resp['tenant_access_control'] = self.tenant_access_control[headers['Tenant-Id']]['features']
            return tenant_resp

        elif results.status_code == Status.HTTP_401_UNAUTHORIZED:
            return {'response': False, 'message': 'Session has expired', 'status_code': results.status_code}

        return {'response': False, 'message': 'Unable to fetch Tenant details'}

    # Get cc, bcc list based on client requirement
    def get_cc_bcc_list(self, tenant_id, candidate_metadata, managers_data, managers_id):
        rm_info, cc_list, bcc_list = {}, [], []
        if tenant_id == 'pathfinder-hcl':
            cc_list.append(candidate_metadata['email'])
            rm_ids = managers_id.get('resource_manager_ids', '').split(',') if managers_id.get('resource_manager_ids', '') else []
            tpg_manager_ids = managers_id.get('tpg_manager_ids', '').split(',') if managers_id.get('tpg_manager_ids', '') else []
            admin_ids = managers_id.get('admin_ids', '').split(',') if managers_id.get('admin_ids', '') else []
            for manager_data in managers_data:
                if manager_data:
                    if manager_data['candidate_id'] in tpg_manager_ids or manager_data['candidate_id'] in admin_ids:
                        cc_list.append(manager_data['email'])
                    if manager_data['candidate_id'] in rm_ids:
                        rm_info = manager_data

        return rm_info, cc_list, bcc_list
