"""consul module"""

import json
from consul import Consul


class ConsulConfig(Consul):
    """This is a class for consul_config."""
    def __init__(self, host, port, http_scheme):
        super().__init__(host, port, scheme=http_scheme)

    def put_config(self, key, value):
        """POST method for put_config"""

        try:
            create_config_data = self.kv.put(key, value)
        except (AttributeError, TypeError):
            print("Failed to create Consul configuration data.")
            create_config_data = None
        except ConnectionError:
            print("Failed to connect to Consul service.")
            create_config_data = None
        except BaseException:
            print("Failed to create Consul configuration data."
                  " Please check consul service connection.")
            create_config_data = None
        return create_config_data

    def get_config(self, key):
        """GET method for get_config."""

        try:
            data = self.kv.get(key, recurse=True)
            config_data = json.loads(data[1][0]['Value'].decode())
        except (AttributeError, TypeError):
            print("Failed to fetch Consul configuration data. "
                  "Please check configuration data configured or not.")
            config_data = None
        except ConnectionError:
            print("Failed to connect to Consul service.")
            config_data = None
        except BaseException:
            print("Failed to fetch Consul configuration data."
                  " Please check consul service connection.")
            config_data = None
        return config_data

