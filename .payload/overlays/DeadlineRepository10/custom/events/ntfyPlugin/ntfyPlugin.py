import requests
import json
import base64

from Deadline.Events import *
from Deadline.Jobs import Job, JobStatus


# ref:
# - https://github.com/michimussato/OpenStudioLandscapes/blob/d08681ad654d749097c672d84fee319db1e5f9ff/src/OpenStudioLandscapes/engine/utils/__init__.py#L894
def get_base64_auth_str(
    username,
    password,
    prefix=None,
):

    if not all([bool(username), bool(password)]):
        raise Exception("username and/or password cannot be empty.")

    # username: str
    # password: str
    credentials_str = f"{username}:{password}"
    credentials_bytes = credentials_str.encode("utf-8")
    credentials_encoded = base64.b64encode(credentials_bytes).decode("ascii")

    return f"{prefix + ' ' if prefix else ''}{credentials_encoded}"


def GetDeadlineEventListener():
    """This is the function that Deadline calls to get an instance of the
    main DeadlineEventListener class.
    """
    return NtfyEventListener()


def CleanupDeadlineEventListener(eventListener):
    """This is the function that Deadline calls when the event plugin is
    no longer in use so that it can get cleaned up.
    """
    eventListener.Cleanup()


class NtfyEventListener(DeadlineEventListener):
    """This is the main DeadlineEventListener class for MyEvent"""
    def __init__(self):
        # Set up the event callbacks here

        # Required in Deadline 10.3 and later:
        # super().__init__()

        self.OnJobSubmittedCallback += self.OnJobSubmitted
        self.OnJobFinishedCallback += self.OnJobFinished

        self.OnJobFailedCallback += self.OnJobFailed

    def Cleanup(self):
        del self.OnJobSubmittedCallback
        del self.OnJobFinishedCallback

        del self.OnJobFailedCallback

    def OnJobSubmitted(self, job):
        # TODO: Connect to pipeline site to notify it that a job has been submitted
        # for a particular shot or task.
        # print(job)
        # self.LogInfo(job)
        self.LogInfo("OnJobSubmitted")
        job_id = job.ID
        self.LogInfo(
            "Job ID = {job_id}".format(
                job_id=job_id,
            )
        )
        # pass

    def OnJobFinished(self, job):
        # TODO: Connect to pipeline site to notify it that the job for a particular
        # shot or task is complete.
        # print(job)
        # self.LogInfo(job)
        self.LogInfo(f"OnJobFinished")
        self.LogInfo("Dir Job = {dir_job}".format(dir_job=dir(job)))
        job_id = job.ID
        self.LogInfo(
            "Job ID = {job_id}".format(
                job_id=job_id,
            )
        )

        require_auth = self.GetBooleanConfigEntry("RequireAuth")
        self.LogInfo(f"ntfy auth required: {require_auth}".format(require_auth=require_auth))

        ntfy_url = self.GetConfigEntry("ntfyURL")
        self.LogInfo(f"ntfy URL: {ntfy_url}".format(ntfy_url=ntfy_url))

        ntfy_topic = self.GetConfigEntry("ntfyTopic")
        self.LogInfo(f"ntfy Topic: {ntfy_topic}".format(ntfy_topic=ntfy_topic))

        ntfy_username = self.GetConfigEntry("ntfyUserName")
        self.LogInfo(f"ntfy username: {ntfy_username}".format(ntfy_username=ntfy_username))

        ntfy_password = self.GetConfigEntry("ntfyPassword")
        self.LogInfo(f"ntfy password: {ntfy_password}".format(ntfy_password=ntfy_password))

        auth = {}
        if require_auth:
            auth = {
                "Authorization": get_base64_auth_str(
                    username=ntfy_username,
                    password=ntfy_password,
                    prefix="Basic",
                ),
            }

        job_details_url = "http://deadline-rcs-runner-10-2.meemoo.lan:8899/api/jobs?JobID={job_id}".format(job_id=job_id)

        # To generate the Authorization header, use standard base64 to encode the colon-separated <username>:<password> and prepend the word Basic, i.e. Authorization: Basic base64(<username>:<password>).
        # Will Pangolin be able to deal with that?
        # -> "Basic Header Auth" for ntfy
        payload = json.dumps(
            {
                "topic": ntfy_topic,
                "title": "Deadline Job Finished.",
                "message": "Job Finished: {job_id}.".format(job_id=job_id),
                "tags": [
                    "white_check_mark",
                ],
                "priority": 3,
                "actions": [
                    {
                        "action": "view",
                        "label": "Job Details",
                        "url": job_details_url,
                    },
                ]
            }
        )

        headers = {
            "Content-Type": "application/json",
            "Markdown": "yes",
            **auth,
        }

        pass
        pass

        result = requests.request(
            method="POST",
            url=ntfy_url,
            headers=headers,
            data=payload,
        )

        # self.LogInfo(result.json())

    def OnJobFailed(self, job):
        """
        ERROR: An error occurred in the "OnJobFailed" function in events plugin 'ntfyPlugin': DeadlineEventPluginException : The Deadline server has the secrets management feature enabled which requires clients to use a TLS connection. You are not currently using a TLS connection, enable TLS to connect to the server.
        """
        # print(job)
        # self.LogInfo(job)
        self.LogInfo("OnJobFailed")
        self.LogInfo("Dir Job = {dir_job}".format(dir_job=dir(job)))
        job_id = job.ID
        self.LogInfo(
            "Job ID = {job_id}".format(
                job_id=job_id,
            )
        )

        require_auth = self.GetBooleanConfigEntry("RequireAuth")
        self.LogInfo(f"ntfy auth required: {require_auth}".format(require_auth=require_auth))

        ntfy_url = self.GetConfigEntry("ntfyURL")
        self.LogInfo(f"ntfy URL: {ntfy_url}".format(ntfy_url=ntfy_url))

        ntfy_topic = self.GetConfigEntry("ntfyTopic")
        self.LogInfo(f"ntfy Topic: {ntfy_topic}".format(ntfy_topic=ntfy_topic))

        ntfy_username = self.GetConfigEntry("ntfyUserName")
        self.LogInfo(f"ntfy username: {ntfy_username}".format(ntfy_username=ntfy_username))

        ntfy_password = self.GetConfigEntry("ntfyPassword")
        self.LogInfo(f"ntfy password: {ntfy_password}".format(ntfy_password=ntfy_password))

        auth = {}
        if require_auth:
            auth = {
                "Authorization": get_base64_auth_str(
                    username=ntfy_username,
                    password=ntfy_password,
                    prefix="Basic",
                ),
            }

        job_details_url = "http://deadline-rcs-runner-10-2.meemoo.lan:8899/api/jobs?JobID={job_id}".format(job_id=job_id)

        # To generate the Authorization header, use standard base64 to encode the colon-separated <username>:<password> and prepend the word Basic, i.e. Authorization: Basic base64(<username>:<password>).
        # Will Pangolin be able to deal with that?
        # -> "Basic Header Auth" for ntfy
        payload = json.dumps(
            {
                "topic": ntfy_topic,
                "title": "Deadline Job Failed.",
                "message": "Job Failed: {job_id}.".format(job_id=job_id),
                "tags": [
                    "rotating_light",
                ],
                "priority": 4,
                "actions": [
                    {
                        "action": "view",
                        "label": "Job Details",
                        "url": job_details_url,
                    },
                ]
            }
        )

        headers = {
            "Content-Type": "application/json",
            "Markdown": "yes",
            **auth,
        }

        result = requests.request(
            method="POST",
            url=ntfy_url,
            headers=headers,
            data=payload,
        )

        # self.LogInfo(result.json())


        # requests.post(
        #     "https://ntfy.sh/mytopic",
        #     data="Backup successful 😀".encode(encoding='utf-8'),
        # )
        # pass
