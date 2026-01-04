import rollbar
import requests

class EventLoggingService:
    def __init__(self):
        from app import app
        self.logging_url = app.config['LOGGING_URL']
        self.headers = app.config['JSON_REQUEST_HEADERS']
        self.is_logging = app.config['IS_LOGGING']

    def push_data(self,logging_payload):
        """
        posting event payload to event logger API(event_loging_producer)
        """
        if self.is_logging:
            if not logging_payload.get("client_id"):
                print("Client id missing on event logging *******",flush=True)
                rollbar.report_message('client_id missing for logging', 'error', extra_data=logging_payload)
                return
            try:
                response = requests.post(url=self.logging_url, json=logging_payload, headers=self.headers)
                result = response.json()
                if not result.get('response'):
                    rollbar.report_message('logging_failure', 'error', extra_data=result)
                    print(f"Result from event_logger_service : {result}",flush=True)
            except Exception as e:
                print(f"Exception on posting data to event logger : {str(e)}",flush=True)
                rollbar.report_exc_info()
        else:
            print("Event logging is disabled for this service",flush=True)
