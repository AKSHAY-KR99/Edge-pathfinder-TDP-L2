from logging_package.PushLogData import PushLogData


class UsageMatricsController:
    """This is a class for usage matrics."""

    def __init__(self):
        from app import app
        self.requests = app.config['REQUESTS'].req
        self.logging_url = app.config['LOGGING_URL']

    def save_usage_matrices(self, payload):
        """Save Usage Matrics"""
        logs_destination = "{}/usage_matrices".format(self.logging_url)
        try:
            push_logs = PushLogData(payload, logs_destination)
            push_logs.push_log_data()
            results = {"response": True}
            return results

        except BaseException as e:
            print(e)
            results = {"response": True}
            return results

