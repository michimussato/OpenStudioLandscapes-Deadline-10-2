<!-- TOC -->
* [Deadline Event Plugins](#deadline-event-plugins)
<!-- TOC -->

---

# Deadline Event Plugins

Status: `WIP`

> [!TIP]
> 
> Goal: integrate `ntfy` into 
> Deadline.

References:
- [Deadline 10.2 - Event Plugins](https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/event-plugins.html)
  - [Scripting Overview](https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/scripting-overview.html#scripting-overview-ref-label)
  - [Scripting Reference](https://docs.thinkboxsoftware.com/products/deadline/10.2/2_Scripting%20Reference/index.html)
  - [Event Plugins - Event Callback Details](https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/event-plugins.html#event-plugins-detailed-ref-label)
  - [Code Completion for the Deadline Scripting API](https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/scripting-overview.html#scripting-overview-migration-ref-label)
  - Guides
    - [Creating an Event Plug-in](https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/event-plugins.html#cron-scheduled-event)
    - 
- [ntfy.sh - Docs](https://docs.ntfy.sh/)

Previous attempts for custom event plugins:
- [OpenStudioLandscapes-Deadline-10-2-DeadlineRepository10-OverlayFS - Kitsu](https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2-DeadlineRepository10-OverlayFS/tree/main/disabled/DeadlineRepository10/custom/events/Kitsu)

ntfy resources:
- [Dagster Resource Definition](https://github.com/michimussato/OpenStudioLandscapes-OpenRV-Builder/blob/main/src/OpenStudioLandscapes/OpenRV_Builder/resources.py#L50)
- [Dagster Sensor Implementation](https://github.com/michimussato/OpenStudioLandscapes-OpenRV-Builder/blob/2cb3049a4b5919504e0f0f6bd6c030ba0dc5bf2d/src/OpenStudioLandscapes/OpenRV_Builder/sensors.py#L70)

Default event plugins live in 
- `DeadlineRepository10/events`
However, custom event plugins should be placed in
- `DeadlineRepository10/custom/events`

The structure of an event plugin is
- `events`
  - `MyPlugin`
    - [`MyPlugin.py`](https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/event-plugins.html#py-file)
    - [`MyPlugin.param`](https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/event-plugins.html#param-file)

Accessing and configuring Event Plugins in Deadline Monitor:
- `Tools` -> `Configure Events...`

---

Deploy (`scp`)

```shell
scp -p  -r \
    /home/michael/git/backup_copy/repos/OpenStudioLandscapes/.features/OpenStudioLandscapes-Deadline-10-2/.payload/overlays/DeadlineRepository10/custom/events/ntfyPlugin \
    user@miniboss.meemoo.lan:/data/local/.openstudiolandscapes/.landscapes/.persistent/OpenStudioLandscapes-Deadline-10-2/data/opt/Thinkbox/DeadlineRepository10/custom/events/
```

Deploy (`rsync`)

```shell
rsync \
    --progress \
    --recursive \
    --chmod=u+rwx,g+rwx,o+rwx \
    --chown=65534:65534 \
    /home/michael/git/backup_copy/repos/OpenStudioLandscapes/.features/OpenStudioLandscapes-Deadline-10-2/.payload/overlays/DeadlineRepository10/custom/events/ \
    user@miniboss.meemoo.lan:/data/local/.openstudiolandscapes/.landscapes/.persistent/OpenStudioLandscapes-Deadline-10-2/data/opt/Thinkbox/DeadlineRepository10/custom/events/
# apparently, the result will have user:user instead of the
# desired nobody:nogroup. fix later
```

Permissions (Reference)

```
$ ls -alR  /data/local/.openstudiolandscapes/.landscapes/.persistent/OpenStudioLandscapes-Deadline-10-2/data/opt/Thinkbox/DeadlineRepository10/events/Rez
Rez:
total 24
drwxrwxrwx  2 nobody nogroup 4096 Mar 21  2026 .
drwxrwxrwx 13 nobody nogroup 4096 Mar 21  2026 ..
-rwxrwxrwx  1 nobody nogroup 1436 Apr 17  2023 Rez.param
-rwxrwxrwx  1 nobody nogroup 9201 Apr 17  2023 Rez.py
```

Permissions (after deployment with `scp`)

```
$ ls -alR ntfyPlugin
ntfyPlugin:
total 16
drwxr-xr-x 2 user   user    4096 Dec  9 09:36 .
drwxrwxrwx 3 nobody nogroup 4096 Dec  9 09:36 ..
-rw-r--r-- 1 user   user     973 Dec  9 09:36 ntfyPlugin.param
-rw-r--r-- 1 user   user    1427 Dec  9 09:36 ntfyPlugin.py
```

- Do permissions matter?

Deadline will register
```
[...]
Detected new event plugin ntfyPlugin in the Repository, it will now be initialized
[...]
```
and reload
```
[...]
Detected modifications to event plugin ntfyPlugin in the Repository, it will now be re-initialized 
[...]
```
the new plugin automatically.

However, reload can be initiated manually:
- `Tools` -> `Synchronize Monitor Scripts and Plugins...`

In case of a failure, Deadline Monitor will print something like:
```
Event plugin 'ntfyPlugin' could not be loaded from the repository 
because: Error executing event plugin script 
"/home/michael/Thinkbox/Deadline10/cache/fwlDOr14GMCPnnGiXWIk7HKwepQ/custom/events/ntfyPlugin/ntfyPlugin.py": 
SyntaxError : ('invalid syntax', ('<fstring>', 1, 9, '(job_id = )')) (Deadline.Events.DeadlineEventPluginException)
```

If there are no events coming from the workers: it
takes some time for all plugins to propagate to the full
infrastructure. Deadline will deploy copies of plugins
to all connected workers in intervals. It seems like
these intervals are roughly 5 minutes.

On a worker:
```
2026-12-09T12:25:10.141037041Z Detected modifications to event plugin ntfyPlugin in the Repository, it will now be re-initialized
2026-12-09T12:30:10.249830516Z Detected modifications to event plugin ntfyPlugin in the Repository, it will now be re-initialized
2026-12-09T12:35:10.330529372Z Detected modifications to event plugin ntfyPlugin in the Repository, it will now be re-initialized
```