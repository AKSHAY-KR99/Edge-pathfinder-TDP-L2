try:
    from logging_package.PushLogData import PushLogData
except ImportError:
    print("Unable to import logging package")


class LoggingService:
    """This is a class for logging."""

    def __init__(self):
        from app import app
        self.logging_url = app.config['LOGGING_URL']
        self.logs_destination = "{}/usage_matrices".format(self.logging_url)

    def log_metrics(self, payload: dict) -> dict:
        """Save Usage Metrics"""
        try:
            push_logs = PushLogData(payload, self.logs_destination)
            push_logs.push_log_data()
            results = {"response": True}
            return results

        except BaseException as e:
            print(e)
            results = {"response": True}
            return results
