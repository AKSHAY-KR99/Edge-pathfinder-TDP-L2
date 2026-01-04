from flask import request
from flask_restful import Resource

from controllers.authentication.authentication_controller import AuthenticationController
from controllers.tenants.tenant_access_controller import TenantAccessController

class TenantAccessControl(Resource):
    """This is a class for tenant access controller"""
    def get(self):
        """GET method to fetch the tenant info"""
        headers = request.headers
        tenants = TenantAccessController()
        tenant_access_control = tenants.tenant_access_info(headers)

        return tenant_access_control


