try:
    from default_policies.DefaultPolicies import AllPolicies
except ImportError:
    print('Unable to load policies')


class PolicyConfigController:
    """This is a class for policy config."""

    def __init__(self):
        from app import policy_notifications
        self.policy_notifications = policy_notifications

    def policy_check(self, policy_candidate_payload, policy_job_payload):
        all_policies = AllPolicies()
        policy_data = all_policies.policy_call(policy_candidate_payload, policy_job_payload)
        job_responses_list = []
        for job in policy_data:
            job_id = job["job_id"]
            apply_job = job["apply_job"]
            if apply_job:
                job_response = dict()
                job_response["job_id"] = job_id
                job_response["apply_job"] = apply_job
                job_responses_list.append(job_response)

            else:
                job_response = {}
                policy_response_messages = []
                failed_policy_name = []
                for policy in job["policy_responses"]:
                    if policy["policy_name"] == "policy1":
                        response_message = "line manager approval required"
                        policy_response_messages.append(response_message)
                        failed_policy_name.append(policy["policy_name"])

                    elif policy["policy_name"] == "policy7":
                        response_message = self.policy_notifications[policy["policy_name"]].format(
                            policy["policy_response"]["job_start_date"])
                        policy_response_messages.append(response_message)
                        failed_policy_name.append(policy["policy_name"])
                    else:
                        response_message = self.policy_notifications[policy["policy_name"]]
                        policy_response_messages.append(response_message)
                        failed_policy_name.append(policy["policy_name"])
                job_response["job_id"] = job_id
                job_response["policy_response_messages"] = "|".join(policy_response_messages)
                job_response["apply_job"] = apply_job
                job_response["failed_policy_name"]=failed_policy_name
                job_responses_list.append(job_response)

        final_response = {"response": job_responses_list}
        return final_response
