import requests
import json
import base64
import textwrap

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

        self.OnJobStartedCallback += self.OnJobStarted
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

        """
        2026-12-09 12:39:49:  INFO: Dir Job = ['AWSPortalAssets', 'AuxiliarySubmissionFileNames', 'BadSlaves', 'BatchName', 'ChunkSize', 'Comment',
               'CompareTo', 'CompletedChunks', 'CompletedDateTime', 'CompletedDateTimeString', 'CompletedFrames',
               'ConcurrencyToken', 'ConcurrentTasks', 'CustomEventPluginDirectory', 'CustomPluginDirectory',
               'DeleteJobEnvironmentKey', 'DeleteJobExtraInfoKey', 'Department', 'DisabledScheduleTime',
               'EmailNotification', 'EnableAutoTimeout', 'EnableFrameTimeouts', 'EnableTimeoutsForScriptTasks',
               'EnvironmentDictionary', 'Equals', 'ErrorReports', 'EventOptIns', 'ExtraElements', 'ExtraInfo0',
               'ExtraInfo1', 'ExtraInfo2', 'ExtraInfo3', 'ExtraInfo4', 'ExtraInfo5', 'ExtraInfo6', 'ExtraInfo7',
               'ExtraInfo8', 'ExtraInfo9', 'ExtraInfoDictionary', 'ExtraInfoKeyValues', 'FailedChunks',
               'FailureDetectionJobErrors', 'FailureDetectionTaskErrors', 'Finalize', 'FirstFrame',
               'FrameDependencyOffsetEnd', 'FrameDependencyOffsetStart', 'Frames', 'FramesList', 'FridayStartTime',
               'FridayStopTime', 'GetEstimatedRemainingTime', 'GetFullOutputFileNamesForTask',
               'GetFullOutputTileFileNamesForTask', 'GetHashCode', 'GetJobEnvironmentKeyValue', 'GetJobEnvironmentKeys',
               'GetJobExtraInfoKeyValue', 'GetJobExtraInfoKeyValueWithDefault', 'GetJobExtraInfoKeys',
               'GetJobInfoKeyValue', 'GetJobInfoKeys', 'GetJobPluginInfoKeyValue', 'GetJobPluginInfoKeys',
               'GetOutputFileNamesForTask', 'GetOutputTileFileNamesForTask', 'GetType', 'GetUniqueHash',
               'GetUniqueJobName', 'Group', 'HasDependencies', 'ID', 'IgnoreBadJobDetection', 'InitialCompletedTaskIds',
               'InitialUncompletedTaskIds', 'InitializePluginTimeout', 'InitializePluginTimeoutSeconds',
               'InterruptibleFlag', 'InterruptiblePercentage', 'IsBeingPurged', 'IsCorrupted', 'IsFrameDependent',
               'IsSubmitted', 'JobAuxiliarySubmissionFileNames', 'JobBatchName', 'JobCleanupDays', 'JobComment',
               'JobCompletedDateTime', 'JobCompletedTasks', 'JobConcurrentTasks', 'JobCustomEventPluginDirectory',
               'JobCustomPluginDirectory', 'JobDepartment', 'JobDependencies', 'JobDependencyIDs',
               'JobDependencyPercentage', 'JobDependencyPercentageValue', 'JobEmailNotification',
               'JobEnableAutoTimeout', 'JobEnableFrameTimeouts', 'JobEnableTimeoutsForScriptTasks', 'JobExtraInfo0',
               'JobExtraInfo1', 'JobExtraInfo2', 'JobExtraInfo3', 'JobExtraInfo4', 'JobExtraInfo5', 'JobExtraInfo6',
               'JobExtraInfo7', 'JobExtraInfo8', 'JobExtraInfo9', 'JobFailedTasks', 'JobFailureDetectionJobErrors',
               'JobFailureDetectionTaskErrors', 'JobForceReloadPlugin', 'JobFrameDependencyOffsetEnd',
               'JobFrameDependencyOffsetStart', 'JobFrames', 'JobFramesList', 'JobFramesPerTask', 'JobFridayStartTime',
               'JobFridayStopTime', 'JobGroup', 'JobId', 'JobIgnoreBadSlaveDetection', 'JobInfoFromJob',
               'JobInitializePluginTimeoutSeconds', 'JobInterruptible', 'JobInterruptiblePercentage',
               'JobIsFrameDependent', 'JobLimitGroups', 'JobLimitTasksToNumberOfCpus', 'JobListedSlaves',
               'JobMachineLimit', 'JobMachineLimitProgress', 'JobMaintenanceJob', 'JobMaintenanceJobEndFrame',
               'JobMaintenanceJobStartFrame', 'JobMinRenderTimeSeconds', 'JobMondayStartTime', 'JobMondayStopTime',
               'JobName', 'JobNotificationEmails', 'JobNotificationNote', 'JobNotificationTargets', 'JobOnJobComplete',
               'JobOnTaskTimeout', 'JobOutputDirectories', 'JobOutputFileNames', 'JobOutputTileFileNames',
               'JobOverrideAutoJobCleanup', 'JobOverrideJobCleanup', 'JobOverrideJobCleanupDays',
               'JobOverrideJobCleanupType', 'JobOverrideJobFailureDetection', 'JobOverrideNotificationMethod',
               'JobOverrideTaskExtraInfoNames', 'JobOverrideTaskFailureDetection', 'JobPendingTasks', 'JobPlugin',
               'JobPool', 'JobPopupNotification', 'JobPostJobScript', 'JobPostTaskScript', 'JobPreJobScript',
               'JobPreTaskScript', 'JobPriority', 'JobProtected', 'JobQueuedTasks', 'JobRenderingTasks',
               'JobRequiredAssets', 'JobResumeOnCompleteDependencies', 'JobResumeOnDeletedDependencies',
               'JobResumeOnFailedDependencies', 'JobSaturdayStartTime', 'JobSaturdayStopTime', 'JobScheduledDays',
               'JobScheduledStartDateTime', 'JobScheduledStopDateTime', 'JobScheduledType', 'JobScriptDependencies',
               'JobSecondaryPool', 'JobSendJobErrorWarning', 'JobSequentialJob', 'JobStartJobTimeoutSeconds',
               'JobStartedDateTime', 'JobStatus', 'JobSubmitDateTime', 'JobSubmitMachine', 'JobSundayStartTime',
               'JobSundayStopTime', 'JobSuppressEvents', 'JobSuspendedTasks', 'JobSynchronizeAllAuxiliaryFiles',
               'JobTaskCount', 'JobTaskExtraInfoName0', 'JobTaskExtraInfoName1', 'JobTaskExtraInfoName2',
               'JobTaskExtraInfoName3', 'JobTaskExtraInfoName4', 'JobTaskExtraInfoName5', 'JobTaskExtraInfoName6',
               'JobTaskExtraInfoName7', 'JobTaskExtraInfoName8', 'JobTaskExtraInfoName9', 'JobTaskTimeoutSeconds',
               'JobThursdayStartTime', 'JobThursdayStopTime', 'JobTileJob', 'JobTileJobFrame', 'JobTileJobTileCount',
               'JobTileJobTilesInX', 'JobTileJobTilesInY', 'JobTuesdayStartTime', 'JobTuesdayStopTime',
               'JobUseJobEnvironmentOnly', 'JobUserName', 'JobWednesdayStartTime', 'JobWednesdayStopTime',
               'JobWhitelistFlag', 'LastFrame', 'LastWriteTime', 'LimitGroups', 'LimitTasksToNumberOfCpus',
               'ListedSlaves', 'LogReportFileNames', 'LogReportLastWriteTime', 'MachineLimit', 'MachineLimitProgress',
               'MaintenanceJob', 'MaintenanceJobEndFrame', 'MaintenanceJobStartFrame', 'MemberwiseClone',
               'MinRenderTime', 'MinRenderTimeSeconds', 'MondayStartTime', 'MondayStopTime', 'Name',
               'NotificationEmails', 'NotificationNote', 'NotificationTargets', 'OnJobComplete', 'OnTaskTimeout',
               'OutputDirectories', 'OutputFileNames', 'OutputTileFileNames', 'Overloads', 'OverrideAutoJobCleanup',
               'OverrideJobCleanup', 'OverrideJobCleanupType', 'OverrideJobFailureDetection',
               'OverrideNotificationMethod', 'OverrideTaskExtraInfoNames', 'OverrideTaskFailureDetection',
               'PathMappingRules', 'PendingChunks', 'PluginDataFileName', 'PluginDataFileSize', 'PluginInfoDictionary',
               'PluginName', 'Pool', 'PopupNotification', 'PostJobScript', 'PostTaskScript', 'PreJobScript',
               'PreTaskScript', 'Priority', 'Properties', 'Protected', 'QueuedChunks', 'ReferenceEquals', 'RegionName',
               'ReloadRenderer', 'RemTimeThreshold', 'RenderingChunks', 'RequiredAssets',
               'ResumeOnCompleteDependencies', 'ResumeOnDeletedDependencies', 'ResumeOnFailedDependencies',
               'SanitizeJob', 'SaturdayStartTime', 'SaturdayStopTime', 'ScheduledDays', 'ScheduledStartDateTime',
               'ScheduledStopDateTime', 'ScheduledType', 'ScriptDependencies', 'SecondaryPool', 'SendJobErrorWarning',
               'SequentialJobFlag', 'SetDefaults', 'SetJobDependencyIDs', 'SetJobEnvironmentKeyValue',
               'SetJobExtraInfoKeyValue', 'SetJobLimitGroups', 'SetJobNotificationEmails', 'SetJobNotificationTargets',
               'SetJobPluginInfoKeyValue', 'SetJobRequiredAssets', 'SetScriptDependencies', 'SingleTaskProgress',
               'StartJobTimeout', 'StartJobTimeoutSeconds', 'StartedDateTime', 'StartedDateTimeString', 'Status',
               'SubmitDateTime', 'SubmitDateTimeString', 'SubmitMachineName', 'SubmitUserName', 'SundayStartTime',
               'SundayStopTime', 'SuppressEvents', 'SuspendedChunks', 'SynchronizeAllAuxiliaryFiles', 'TaskCount',
               'TaskExtraInfoName0', 'TaskExtraInfoName1', 'TaskExtraInfoName2', 'TaskExtraInfoName3',
               'TaskExtraInfoName4', 'TaskExtraInfoName5', 'TaskExtraInfoName6', 'TaskExtraInfoName7',
               'TaskExtraInfoName8', 'TaskExtraInfoName9', 'TaskTimeout', 'TaskTimeoutSeconds', 'ThursdayStartTime',
               'ThursdayStopTime', 'TileJob', 'TileJobFrame', 'TileJobTileCount', 'TileJobTilesInX', 'TileJobTilesInY',
               'ToInfoString', 'ToString', 'TotalRenderTime', 'TotalRenderTimeTicks', 'TuesdayStartTime',
               'TuesdayStopTime', 'UseJobEnvironmentOnly', 'UserName', 'WednesdayStartTime', 'WednesdayStopTime',
               'WhitelistFlag', '__call__', '__class__', '__delattr__', '__delitem__', '__dir__', '__doc__', '__eq__',
               '__format__', '__ge__', '__getattribute__', '__getitem__', '__gt__', '__hash__', '__init__',
               '__init_subclass__', '__iter__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__overloads__',
               '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__setitem__', '__sizeof__', '__str__',
               '__subclasshook__', 'get_AWSPortalAssets', 'get_AuxiliarySubmissionFileNames', 'get_BadSlaves',
               'get_BatchName', 'get_ChunkSize', 'get_Comment', 'get_CompletedChunks', 'get_CompletedDateTime',
               'get_CompletedDateTimeString', 'get_CompletedFrames', 'get_ConcurrencyToken', 'get_ConcurrentTasks',
               'get_CustomEventPluginDirectory', 'get_CustomPluginDirectory', 'get_Department', 'get_EmailNotification',
               'get_EnableAutoTimeout', 'get_EnableFrameTimeouts', 'get_EnableTimeoutsForScriptTasks',
               'get_EnvironmentDictionary', 'get_ErrorReports', 'get_EventOptIns', 'get_ExtraElements',
               'get_ExtraInfo0', 'get_ExtraInfo1', 'get_ExtraInfo2', 'get_ExtraInfo3', 'get_ExtraInfo4',
               'get_ExtraInfo5', 'get_ExtraInfo6', 'get_ExtraInfo7', 'get_ExtraInfo8', 'get_ExtraInfo9',
               'get_ExtraInfoDictionary', 'get_ExtraInfoKeyValues', 'get_FailedChunks', 'get_FailureDetectionJobErrors',
               'get_FailureDetectionTaskErrors', 'get_FirstFrame', 'get_FrameDependencyOffsetEnd',
               'get_FrameDependencyOffsetStart', 'get_Frames', 'get_FramesList', 'get_FridayStartTime',
               'get_FridayStopTime', 'get_Group', 'get_ID', 'get_IgnoreBadJobDetection', 'get_InitialCompletedTaskIds',
               'get_InitialUncompletedTaskIds', 'get_InitializePluginTimeout', 'get_InitializePluginTimeoutSeconds',
               'get_InterruptibleFlag', 'get_InterruptiblePercentage', 'get_IsBeingPurged', 'get_IsFrameDependent',
               'get_IsSubmitted', 'get_JobAuxiliarySubmissionFileNames', 'get_JobBatchName', 'get_JobCleanupDays',
               'get_JobComment', 'get_JobCompletedDateTime', 'get_JobCompletedTasks', 'get_JobConcurrentTasks',
               'get_JobCustomEventPluginDirectory', 'get_JobCustomPluginDirectory', 'get_JobDepartment',
               'get_JobDependencies', 'get_JobDependencyIDs', 'get_JobDependencyPercentage',
               'get_JobDependencyPercentageValue', 'get_JobEmailNotification', 'get_JobEnableAutoTimeout',
               'get_JobEnableFrameTimeouts', 'get_JobEnableTimeoutsForScriptTasks', 'get_JobExtraInfo0',
               'get_JobExtraInfo1', 'get_JobExtraInfo2', 'get_JobExtraInfo3', 'get_JobExtraInfo4', 'get_JobExtraInfo5',
               'get_JobExtraInfo6', 'get_JobExtraInfo7', 'get_JobExtraInfo8', 'get_JobExtraInfo9', 'get_JobFailedTasks',
               'get_JobFailureDetectionJobErrors', 'get_JobFailureDetectionTaskErrors', 'get_JobForceReloadPlugin',
               'get_JobFrameDependencyOffsetEnd', 'get_JobFrameDependencyOffsetStart', 'get_JobFrames',
               'get_JobFramesList', 'get_JobFramesPerTask', 'get_JobFridayStartTime', 'get_JobFridayStopTime',
               'get_JobGroup', 'get_JobId', 'get_JobIgnoreBadSlaveDetection', 'get_JobInitializePluginTimeoutSeconds',
               'get_JobInterruptible', 'get_JobInterruptiblePercentage', 'get_JobIsFrameDependent',
               'get_JobLimitGroups', 'get_JobLimitTasksToNumberOfCpus', 'get_JobListedSlaves', 'get_JobMachineLimit',
               'get_JobMachineLimitProgress', 'get_JobMaintenanceJob', 'get_JobMaintenanceJobEndFrame',
               'get_JobMaintenanceJobStartFrame', 'get_JobMinRenderTimeSeconds', 'get_JobMondayStartTime',
               'get_JobMondayStopTime', 'get_JobName', 'get_JobNotificationEmails', 'get_JobNotificationNote',
               'get_JobNotificationTargets', 'get_JobOnJobComplete', 'get_JobOnTaskTimeout', 'get_JobOutputDirectories',
               'get_JobOutputFileNames', 'get_JobOutputTileFileNames', 'get_JobOverrideAutoJobCleanup',
               'get_JobOverrideJobCleanup', 'get_JobOverrideJobCleanupDays', 'get_JobOverrideJobCleanupType',
               'get_JobOverrideJobFailureDetection', 'get_JobOverrideNotificationMethod',
               'get_JobOverrideTaskExtraInfoNames', 'get_JobOverrideTaskFailureDetection', 'get_JobPendingTasks',
               'get_JobPlugin', 'get_JobPool', 'get_JobPopupNotification', 'get_JobPostJobScript',
               'get_JobPostTaskScript', 'get_JobPreJobScript', 'get_JobPreTaskScript', 'get_JobPriority',
               'get_JobProtected', 'get_JobQueuedTasks', 'get_JobRenderingTasks', 'get_JobRequiredAssets',
               'get_JobResumeOnCompleteDependencies', 'get_JobResumeOnDeletedDependencies',
               'get_JobResumeOnFailedDependencies', 'get_JobSaturdayStartTime', 'get_JobSaturdayStopTime',
               'get_JobScheduledDays', 'get_JobScheduledStartDateTime', 'get_JobScheduledStopDateTime',
               'get_JobScheduledType', 'get_JobScriptDependencies', 'get_JobSecondaryPool',
               'get_JobSendJobErrorWarning', 'get_JobSequentialJob', 'get_JobStartJobTimeoutSeconds',
               'get_JobStartedDateTime', 'get_JobStatus', 'get_JobSubmitDateTime', 'get_JobSubmitMachine',
               'get_JobSundayStartTime', 'get_JobSundayStopTime', 'get_JobSuppressEvents', 'get_JobSuspendedTasks',
               'get_JobSynchronizeAllAuxiliaryFiles', 'get_JobTaskCount', 'get_JobTaskExtraInfoName0',
               'get_JobTaskExtraInfoName1', 'get_JobTaskExtraInfoName2', 'get_JobTaskExtraInfoName3',
               'get_JobTaskExtraInfoName4', 'get_JobTaskExtraInfoName5', 'get_JobTaskExtraInfoName6',
               'get_JobTaskExtraInfoName7', 'get_JobTaskExtraInfoName8', 'get_JobTaskExtraInfoName9',
               'get_JobTaskTimeoutSeconds', 'get_JobThursdayStartTime', 'get_JobThursdayStopTime', 'get_JobTileJob',
               'get_JobTileJobFrame', 'get_JobTileJobTileCount', 'get_JobTileJobTilesInX', 'get_JobTileJobTilesInY',
               'get_JobTuesdayStartTime', 'get_JobTuesdayStopTime', 'get_JobUseJobEnvironmentOnly', 'get_JobUserName',
               'get_JobWednesdayStartTime', 'get_JobWednesdayStopTime', 'get_JobWhitelistFlag', 'get_LastFrame',
               'get_LastWriteTime', 'get_LimitGroups', 'get_LimitTasksToNumberOfCpus', 'get_ListedSlaves',
               'get_LogReportFileNames', 'get_LogReportLastWriteTime', 'get_MachineLimit', 'get_MachineLimitProgress',
               'get_MaintenanceJob', 'get_MaintenanceJobEndFrame', 'get_MaintenanceJobStartFrame', 'get_MinRenderTime',
               'get_MinRenderTimeSeconds', 'get_MondayStartTime', 'get_MondayStopTime', 'get_Name',
               'get_NotificationEmails', 'get_NotificationNote', 'get_NotificationTargets', 'get_OnJobComplete',
               'get_OnTaskTimeout', 'get_OutputDirectories', 'get_OutputFileNames', 'get_OutputTileFileNames',
               'get_OverrideAutoJobCleanup', 'get_OverrideJobCleanup', 'get_OverrideJobCleanupType',
               'get_OverrideJobFailureDetection', 'get_OverrideNotificationMethod', 'get_OverrideTaskExtraInfoNames',
               'get_OverrideTaskFailureDetection', 'get_PathMappingRules', 'get_PendingChunks',
               'get_PluginDataFileName', 'get_PluginDataFileSize', 'get_PluginInfoDictionary', 'get_PluginName',
               'get_Pool', 'get_PopupNotification', 'get_PostJobScript', 'get_PostTaskScript', 'get_PreJobScript',
               'get_PreTaskScript', 'get_Priority', 'get_Properties', 'get_Protected', 'get_QueuedChunks',
               'get_RegionName', 'get_ReloadRenderer', 'get_RemTimeThreshold', 'get_RenderingChunks',
               'get_RequiredAssets', 'get_ResumeOnCompleteDependencies', 'get_ResumeOnDeletedDependencies',
               'get_ResumeOnFailedDependencies', 'get_SaturdayStartTime', 'get_SaturdayStopTime', 'get_ScheduledDays',
               'get_ScheduledStartDateTime', 'get_ScheduledStopDateTime', 'get_ScheduledType', 'get_ScriptDependencies',
               'get_SecondaryPool', 'get_SendJobErrorWarning', 'get_SequentialJobFlag', 'get_SingleTaskProgress',
               'get_StartJobTimeout', 'get_StartJobTimeoutSeconds', 'get_StartedDateTime', 'get_StartedDateTimeString',
               'get_Status', 'get_SubmitDateTime', 'get_SubmitDateTimeString', 'get_SubmitMachineName',
               'get_SubmitUserName', 'get_SundayStartTime', 'get_SundayStopTime', 'get_SuppressEvents',
               'get_SuspendedChunks', 'get_SynchronizeAllAuxiliaryFiles', 'get_TaskCount', 'get_TaskExtraInfoName0',
               'get_TaskExtraInfoName1', 'get_TaskExtraInfoName2', 'get_TaskExtraInfoName3', 'get_TaskExtraInfoName4',
               'get_TaskExtraInfoName5', 'get_TaskExtraInfoName6', 'get_TaskExtraInfoName7', 'get_TaskExtraInfoName8',
               'get_TaskExtraInfoName9', 'get_TaskTimeout', 'get_TaskTimeoutSeconds', 'get_ThursdayStartTime',
               'get_ThursdayStopTime', 'get_TileJob', 'get_TileJobFrame', 'get_TileJobTileCount', 'get_TileJobTilesInX',
               'get_TileJobTilesInY', 'get_TotalRenderTime', 'get_TotalRenderTimeTicks', 'get_TuesdayStartTime',
               'get_TuesdayStopTime', 'get_UseJobEnvironmentOnly', 'get_UserName', 'get_WednesdayStartTime',
               'get_WednesdayStopTime', 'get_WhitelistFlag', 's_dateTimeParseString', 's_jobIdRegex',
               'set_AWSPortalAssets', 'set_AuxiliarySubmissionFileNames', 'set_BadSlaves', 'set_BatchName',
               'set_ChunkSize', 'set_Comment', 'set_CompletedChunks', 'set_CompletedDateTime',
               'set_CompletedDateTimeString', 'set_CompletedFrames', 'set_ConcurrencyToken', 'set_ConcurrentTasks',
               'set_CustomEventPluginDirectory', 'set_CustomPluginDirectory', 'set_Department', 'set_EmailNotification',
               'set_EnableAutoTimeout', 'set_EnableFrameTimeouts', 'set_EnableTimeoutsForScriptTasks',
               'set_ErrorReports', 'set_EventOptIns', 'set_ExtraElements', 'set_ExtraInfo0', 'set_ExtraInfo1',
               'set_ExtraInfo2', 'set_ExtraInfo3', 'set_ExtraInfo4', 'set_ExtraInfo5', 'set_ExtraInfo6',
               'set_ExtraInfo7', 'set_ExtraInfo8', 'set_ExtraInfo9', 'set_ExtraInfoDictionary',
               'set_ExtraInfoKeyValues', 'set_FailedChunks', 'set_FailureDetectionJobErrors',
               'set_FailureDetectionTaskErrors', 'set_FrameDependencyOffsetEnd', 'set_FrameDependencyOffsetStart',
               'set_FramesList', 'set_FridayStartTime', 'set_FridayStopTime', 'set_Group', 'set_ID',
               'set_IgnoreBadJobDetection', 'set_InitialCompletedTaskIds', 'set_InitialUncompletedTaskIds',
               'set_InitializePluginTimeout', 'set_InitializePluginTimeoutSeconds', 'set_InterruptibleFlag',
               'set_InterruptiblePercentage', 'set_IsBeingPurged', 'set_IsFrameDependent', 'set_IsSubmitted',
               'set_JobBatchName', 'set_JobCleanupDays', 'set_JobComment', 'set_JobConcurrentTasks',
               'set_JobCustomEventPluginDirectory', 'set_JobCustomPluginDirectory', 'set_JobDepartment',
               'set_JobDependencies', 'set_JobDependencyPercentage', 'set_JobDependencyPercentageValue',
               'set_JobEmailNotification', 'set_JobEnableAutoTimeout', 'set_JobEnableFrameTimeouts',
               'set_JobEnableTimeoutsForScriptTasks', 'set_JobExtraInfo0', 'set_JobExtraInfo1', 'set_JobExtraInfo2',
               'set_JobExtraInfo3', 'set_JobExtraInfo4', 'set_JobExtraInfo5', 'set_JobExtraInfo6', 'set_JobExtraInfo7',
               'set_JobExtraInfo8', 'set_JobExtraInfo9', 'set_JobFailureDetectionJobErrors',
               'set_JobFailureDetectionTaskErrors', 'set_JobForceReloadPlugin', 'set_JobFrameDependencyOffsetEnd',
               'set_JobFrameDependencyOffsetStart', 'set_JobFridayStartTime', 'set_JobFridayStopTime', 'set_JobGroup',
               'set_JobIgnoreBadSlaveDetection', 'set_JobInitializePluginTimeoutSeconds', 'set_JobInterruptible',
               'set_JobInterruptiblePercentage', 'set_JobIsFrameDependent', 'set_JobLimitTasksToNumberOfCpus',
               'set_JobMinRenderTimeSeconds', 'set_JobMondayStartTime', 'set_JobMondayStopTime', 'set_JobName',
               'set_JobNotificationNote', 'set_JobOnJobComplete', 'set_JobOnTaskTimeout',
               'set_JobOverrideAutoJobCleanup', 'set_JobOverrideJobCleanup', 'set_JobOverrideJobCleanupDays',
               'set_JobOverrideJobCleanupType', 'set_JobOverrideJobFailureDetection',
               'set_JobOverrideNotificationMethod', 'set_JobOverrideTaskExtraInfoNames',
               'set_JobOverrideTaskFailureDetection', 'set_JobPool', 'set_JobPopupNotification',
               'set_JobPostTaskScript', 'set_JobPreTaskScript', 'set_JobPriority', 'set_JobProtected',
               'set_JobResumeOnCompleteDependencies', 'set_JobResumeOnDeletedDependencies',
               'set_JobResumeOnFailedDependencies', 'set_JobSaturdayStartTime', 'set_JobSaturdayStopTime',
               'set_JobScheduledDays', 'set_JobScheduledStartDateTime', 'set_JobScheduledStopDateTime',
               'set_JobScheduledType', 'set_JobSecondaryPool', 'set_JobSendJobErrorWarning', 'set_JobSequentialJob',
               'set_JobStartJobTimeoutSeconds', 'set_JobSundayStartTime', 'set_JobSundayStopTime',
               'set_JobSuppressEvents', 'set_JobSynchronizeAllAuxiliaryFiles', 'set_JobTaskExtraInfoName0',
               'set_JobTaskExtraInfoName1', 'set_JobTaskExtraInfoName2', 'set_JobTaskExtraInfoName3',
               'set_JobTaskExtraInfoName4', 'set_JobTaskExtraInfoName5', 'set_JobTaskExtraInfoName6',
               'set_JobTaskExtraInfoName7', 'set_JobTaskExtraInfoName8', 'set_JobTaskExtraInfoName9',
               'set_JobTaskTimeoutSeconds', 'set_JobThursdayStartTime', 'set_JobThursdayStopTime',
               'set_JobTuesdayStartTime', 'set_JobTuesdayStopTime', 'set_JobUseJobEnvironmentOnly', 'set_JobUserName',
               'set_JobWednesdayStartTime', 'set_JobWednesdayStopTime', 'set_LastWriteTime', 'set_LimitGroups',
               'set_LimitTasksToNumberOfCpus', 'set_ListedSlaves', 'set_LogReportFileNames',
               'set_LogReportLastWriteTime', 'set_MachineLimit', 'set_MachineLimitProgress', 'set_MaintenanceJob',
               'set_MaintenanceJobEndFrame', 'set_MaintenanceJobStartFrame', 'set_MinRenderTime',
               'set_MinRenderTimeSeconds', 'set_MondayStartTime', 'set_MondayStopTime', 'set_Name',
               'set_NotificationEmails', 'set_NotificationNote', 'set_NotificationTargets', 'set_OnJobComplete',
               'set_OnTaskTimeout', 'set_OutputDirectories', 'set_OutputFileNames', 'set_OutputTileFileNames',
               'set_OverrideAutoJobCleanup', 'set_OverrideJobCleanup', 'set_OverrideJobCleanupType',
               'set_OverrideJobFailureDetection', 'set_OverrideNotificationMethod', 'set_OverrideTaskExtraInfoNames',
               'set_OverrideTaskFailureDetection', 'set_PathMappingRules', 'set_PendingChunks',
               'set_PluginDataFileName', 'set_PluginDataFileSize', 'set_PluginName', 'set_Pool',
               'set_PopupNotification', 'set_PostJobScript', 'set_PostTaskScript', 'set_PreJobScript',
               'set_PreTaskScript', 'set_Priority', 'set_Properties', 'set_Protected', 'set_QueuedChunks',
               'set_RegionName', 'set_ReloadRenderer', 'set_RemTimeThreshold', 'set_RenderingChunks',
               'set_RequiredAssets', 'set_ResumeOnCompleteDependencies', 'set_ResumeOnDeletedDependencies',
               'set_ResumeOnFailedDependencies', 'set_SaturdayStartTime', 'set_SaturdayStopTime', 'set_ScheduledDays',
               'set_ScheduledStartDateTime', 'set_ScheduledStopDateTime', 'set_ScheduledType', 'set_ScriptDependencies',
               'set_SecondaryPool', 'set_SendJobErrorWarning', 'set_SequentialJobFlag', 'set_SingleTaskProgress',
               'set_StartJobTimeout', 'set_StartJobTimeoutSeconds', 'set_StartedDateTime', 'set_StartedDateTimeString',
               'set_Status', 'set_SubmitDateTime', 'set_SubmitDateTimeString', 'set_SubmitMachineName',
               'set_SundayStartTime', 'set_SundayStopTime', 'set_SuppressEvents', 'set_SuspendedChunks',
               'set_SynchronizeAllAuxiliaryFiles', 'set_TaskCount', 'set_TaskExtraInfoName0', 'set_TaskExtraInfoName1',
               'set_TaskExtraInfoName2', 'set_TaskExtraInfoName3', 'set_TaskExtraInfoName4', 'set_TaskExtraInfoName5',
               'set_TaskExtraInfoName6', 'set_TaskExtraInfoName7', 'set_TaskExtraInfoName8', 'set_TaskExtraInfoName9',
               'set_TaskTimeout', 'set_TaskTimeoutSeconds', 'set_ThursdayStartTime', 'set_ThursdayStopTime',
               'set_TileJob', 'set_TileJobFrame', 'set_TileJobTileCount', 'set_TileJobTilesInX', 'set_TileJobTilesInY',
               'set_TotalRenderTime', 'set_TotalRenderTimeTicks', 'set_TuesdayStartTime', 'set_TuesdayStopTime',
               'set_UseJobEnvironmentOnly', 'set_UserName', 'set_WednesdayStartTime', 'set_WednesdayStopTime',
               'set_WhitelistFlag']
        """
        job_id = job.ID
        self.LogInfo(
            "Job ID = {job_id}".format(
                job_id=job_id,
            )
        )

        # batch_name = job.BatchName
        # batch_name = job.JobBatchName
        # job_name = job.Name
        # job_name = job.GetUniqueJobName
        # job_name = job.JobName
        # 2026-12-09T12:51:07.729840895Z INFO: Job ID = 6b194eb1be394f96b43b0ace
        # 2026-12-09T12:51:07.729905046Z INFO: job.BatchName =
        # 2026-12-09T12:51:07.729915482Z INFO: job.JobBatchName =
        # 2026-12-09T12:51:07.729924898Z INFO: job.Name = ntfy test - Gif Render - MoN_shot_workfileRendering_hero.blend - SinCity
        # 2026-12-09T12:51:07.729934423Z INFO: job.GetUniqueJobName = <bound method 'GetUniqueJobName'>
        # 2026-12-09T12:51:07.729944789Z INFO: job.JobName = ntfy test - Gif Render - MoN_shot_workfileRendering_hero.blend - SinCity
        # 2026-12-09T12:51:07.729954503Z INFO: ntfy auth required: True
        # 2026-12-09T12:51:07.729963593Z INFO: ntfy URL: https://ntfy.meemoo.ch
        # 2026-12-09T12:51:07.729972882Z INFO: ntfy Topic: deadline
        # 2026-12-09T12:51:07.729982086Z INFO: ntfy username: michael
        # 2026-12-09T12:51:07.729991216Z INFO: ntfy password: st.gallen

        self.LogInfo(
            "job.BatchName = {}".format(
                job.BatchName,
            )
        )

        self.LogInfo(
            "job.JobBatchName = {}".format(
                job.JobBatchName,
            )
        )

        self.LogInfo(
            "job.Name = {}".format(
                job.Name,
            )
        )

        self.LogInfo(
            "job.GetUniqueJobName() = {}".format(
                job.GetUniqueJobName(),
            )
        )

        self.LogInfo(
            "job.JobName = {}".format(
                job.JobName,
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
                "message": textwrap.dedent(
                    """\
                    **Job Finished**
                    Batch: {batch}
                    Job Name: {job_name}
                    Job ID: `{job_id}`
                    """.format(
                        batch=job.BatchName or "-",
                        job_id=job.ID or "-",
                        job_name=job.Name or "-",
                    )
                ),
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

        result = requests.request(
            method="POST",
            url=ntfy_url,
            headers=headers,
            data=payload,
        )

    def OnJobStarted(self, job):
        # TODO: Connect to pipeline site to notify it that the job for a particular
        # shot or task is complete.
        # print(job)
        # self.LogInfo(job)
        self.LogInfo(f"OnJobStarted")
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
                "title": "Deadline Job Started.",
                "message": textwrap.dedent(
                    """\
                    **Job Started**
                    Batch: {batch}
                    Job Name: {job_name}
                    Job ID: `{job_id}`
                    """.format(
                        batch=job.BatchName or "-",
                        job_id=job.ID or "-",
                        job_name=job.Name or "-",
                    )
                ),
                "tags": [
                    "white_check_mark",
                ],
                "priority": 2,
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
                "message": textwrap.dedent(
                    """\
                    **Job Failed**
                    Batch: {batch}
                    Job Name: {job_name}
                    Job ID: `{job_id}`
                    """.format(
                        batch=job.BatchName or "-",
                        job_id=job.ID or "-",
                        job_name=job.Name or "-",
                    )
                ),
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
