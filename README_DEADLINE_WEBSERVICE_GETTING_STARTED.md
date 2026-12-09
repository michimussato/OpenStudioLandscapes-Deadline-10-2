<!-- TOC -->
* [Deadline Web Service](#deadline-web-service)
    * [Request Translation (Examples)](#request-translation-examples)
        * [LAN <-> WAN](#lan---wan)
        * [Curl](#curl)
        * [Python](#python)
            * [Requests](#requests)
            * [http.client](#httpclient)
    * [jq](#jq)
    * [ffmpeg (and oiiotool)](#ffmpeg-and-oiiotool)
    * [ntfy](#ntfy)
    * [Useful Commands](#useful-commands)
        * [Query all Jobs (GET)](#query-all-jobs-get)
        * [Query Job by JobID](#query-job-by-jobid)
        * [Submit Job (POST)](#submit-job-post)
            * [JobPlugin: CommandLine](#jobplugin-commandline)
                * [Main Job](#main-job)
                * [Child Job](#child-job)
            * [JobPlugin: CommandScript](#jobplugin-commandscript)
                * [Aux Files](#aux-files)
                * [Job Files](#job-files)
<!-- TOC -->

---

# Deadline Web Service

Communication with Deadline can take place via RCS or
Web Service. This is a Getting Started Guide for
[Web Service interaction using Rest](https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/index-rest-api.html).

> [!NOTE]
>
> In the OpenStudioLandscapes context, we'll
> assume that the `deadline-webservice-runner-10-2`
> service can be reached both from the LAN and from the WAN:
> - LAN: `deadline-webservice-runner-10-2.meemoo.lan:8899`
> - WAN: `deadline-webservice.pangolin.meemoo.ch:80`
>   - Pangolin:
>     - [x] Platform SSO
>     - Basic Header Auth
>       - Username: `deadline-webserver`
>       - Password: `asdf1234fdsa`

## Request Translation (Examples)

> [!TIP]
>
> Postman can help, translating requests from 
> one template into another, i.e. `curl` to 'Python - Requests'.

### LAN <-> WAN

The LAN query

```shell
curl \
    --location \
    --request GET \
    http://deadline-webservice-runner-10-2.meemoo.lan:8899/api/jobs
```

Is equivalent to the WAN query:

```shell
curl \
    --user "deadline-webserver:asdf1234fdsa" \
    --location \
    --request GET \
    https://deadline-webservice.pangolin.meemoo.ch:80/api/jobs
```

Instead of `--user`, we can use `--header` with a hash also:

```shell
HASH=$(echo -n "deadline-webserver:asdf1234fdsa" | base64)

curl \
    --header "Authorization: Basic ${HASH}" \
    --location \
    --request GET \
    https://deadline-webservice.pangolin.meemoo.ch/api/jobs
```

### Curl

```shell
curl \
    --location \
    --request GET \
    http://deadline-webservice-runner-10-2.meemoo.lan:8899/api/jobs
```

### Python

#### Requests

```python
import requests

url = "http://deadline-webservice-runner-10-2.meemoo.lan:8899/api/jobs"

payload = {}
headers = {}

response = requests.request("GET", url, headers=headers, data=payload)

print(response.text)
```

#### http.client

```python
import http.client

conn = http.client.HTTPConnection("deadline-webservice-runner-10-2.meemoo.lan", 8899)
payload = ''
headers = {}
conn.request("GET", "/api/jobs", payload, headers)
res = conn.getresponse()
data = res.read()
print(data.decode("utf-8"))
```

## jq

[`jq` Manual](https://manpages.org/jq)

`jq` can be used to parse JSON data in `bash`.
For example, if the response is a list of dictionaries
(`[{}, {}, {}]`), we can print each dictinary by
providing the following options to `jq`:
`--raw-output '.[]'`.
In the context of [Query all Jobs](#query-all-jobs),
we could filter the result by only printing the `_id`:
`--raw-output '.[] | ._id'`

> [!TIP]
>
> For simplicity, the use of options for `jq` is reduced
> to the very basics.

## ffmpeg (and oiiotool)

Child PluginInfo:
- ```
  "PluginInfo": {
    "Arguments": "-c \"oiiotool -i '/data/share/AWSPortalRoot1/out/Test Production/Shot/SH030/Rendering/148/raw/MoN_shot_rendering_v044_4-4-3.<STARTFRAME%4>.exr' --create-dir -o '/data/share/AWSPortalRoot1/out/Test Production/Shot/SH030/Rendering/148/oiio/oiio_png/MoN_shot_rendering_v044_4-4-3.<STARTFRAME%4>.png'\"",
    "Executable": "/usr/bin/ffmpeg"
  }
  ```
  
We have `ffmpeg` on `minions`
```
root@minion01:/opt/Thinkbox# ffmpeg -version
ffmpeg version 4.3.9-0+deb11u2 Copyright (c) 2000-2025 the FFmpeg developers
built with gcc 10 (Debian 10.2.1-6)
configuration: --prefix=/usr --extra-version=0+deb11u2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --enable-avresample --disable-filter=resample --enable-gnutls --enable-ladspa --enable-libaom --enable-libass --enable-libbluray --enable-libbs2b --enable-libcaca --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libgme --enable-libgsm --enable-libjack --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-libpulse --enable-librabbitmq --enable-librsvg --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libsrt --enable-libssh --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwavpack --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzmq --enable-libzvbi --enable-lv2 --enable-omx --enable-openal --enable-opencl --enable-opengl --enable-sdl2 --enable-pocketsphinx --enable-libmfx --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-libx264 --enable-shared
libavutil      56. 51.100 / 56. 51.100
libavcodec     58. 91.100 / 58. 91.100
libavformat    58. 45.100 / 58. 45.100
libavdevice    58. 10.100 / 58. 10.100
libavfilter     7. 85.100 /  7. 85.100
libavresample   4.  0.  0 /  4.  0.  0
libswscale      5.  7.100 /  5.  7.100
libswresample   3.  7.100 /  3.  7.100
libpostproc    55.  7.100 / 55.  7.100
```

Version 4... `Option pattern_type not found.`
- https://superuser.com/a/667248
`Could find no file with path '/data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_42/Poster/Image%04d.png' and index in the range 0-4`
- https://stackoverflow.com/a/54974914/2207196
  - `-start_number 1001`
- `no such file or director`
  - https://stackoverflow.com/questions/43571272/ffmpeg-create-output-directory-hierarchy#comment101993465_54465265
    - `-strftime 1 -strftime_mkdir 1`
    - Doesn't work with version 4
- we could leverage Nix
  - ```
    $ nix run nixpkgs#ffmpeg -- -version
    ffmpeg version 8.1.3 Copyright (c) 2000-2026 the FFmpeg developers
    ```
    - results in version 9 on minions :P
  - ```
    $ nix run nixpkgs/release-26.05#ffmpeg -- -version
    ffmpeg version 8.1.3 Copyright (c) 2000-2026 the FFmpeg developers
    ```
    - results in version 8 on minions :P
  - Testing...
    - [ ] success
    - `"Arguments": "mkdir -p $(dirname ${OUTPUT}) && nix run nixpkgs#ffmpeg -- -framerate 24 -start_number 1001 -i ${INPUT} -sws_dither a_dither -y ${OUTPUT}",`

```
root@minion01:/opt/Thinkbox# which ffmpeg
/usr/bin/ffmpeg
```

## ntfy

How can we leverage notification services 
to push notifications?

## Useful Commands

### Query all Jobs (GET)

```shell
curl \
    --location \
    --request GET \
    http://deadline-webservice-runner-10-2.meemoo.lan:8899/api/jobs | jq
```

### Query Job by JobID

```shell
curl \
    --location \
    --request GET \
    http://deadline-webservice-runner-10-2.meemoo.lan:8899/api/jobs?JobID=6b17bb6cbe394f96b43b073e | jq
```

### Submit Job (POST)

> [!NOTE]
>
> The way how to submit JSON data depends on the version
> of `curl`. Older version will allow the pattern:
> ```shell
> curl \
>     --location \
>     --request POST \
>     http://deadline-webservice-runner-10-2.meemoo.lan:8899/api/jobs \
>     --header "Content-Type: application/json" \
>     --header "Accept-Charset: UTF-8" \
>     --data @/path/to/json/file.json
> ```
> while newer version simplify the pattern:
> ```shell
> curl \
>     --location \
>     --json @/path/to/json/file.json \
>     http://deadline-webservice-runner-10-2.meemoo.lan:8899/api/jobs
> ```
> For simplicity, we'll stick to the *new* way.

How can we use relative `@paths`?

#### JobPlugin: CommandLine

[Application Plugin - Command Line](https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/app-command-line.html#submission-options)
[Manual Job Submission - Tags/Placeholders](https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/manual-submission.html)

##### Main Job

`deadline_job_info.json`:

```json
{
  "AuxFiles": [],
  "IdOnly": false,
  "JobInfo": {
    "BatchName": "Batch: Movie Night - BadSanta_test_44 - rendering - 0_1001-1059_0",
    "ChunkSize": 1,
    "Comment": "Movie Night Farm Test",
    "ConcurrentTasks": 1,
    "Department": "",
    "ForceReloadPlugin": true,
    "FrameDependencyOffsetEnd": 0,
    "FrameDependencyOffsetStart": 0,
    // A stepped frames example:
    // - every 16th
    // - every 8th
    // - every 4th
    // - every 2nd
    // - every 1
    // from 1001-1059
    // would result in the following specification:
    // "Frames": "1001-1059x16,1001-1059x8,1001-1059x4,1001-1059x2,1001-1059x1"
    // Resources:
    // - https://awsthinkbox.zendesk.com/hc/en-us/articles/4990282337303-Frame-List-Formatting-Options-Feb-18-2016
    // - https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/job-submitting.html#frame-list-ref-label
    "Frames": "1001-1059",
    "Group": null,
    "InitialStatus": "Suspended",
    "IsFrameDependent": false,
    "JobDependencies": "",
    "JobDependencyPercentage": -1,
    "LimitConcurrentTasksToNumberOfCpus": true,
    "MachineName": "lenovo",
    "OnJobComplete": "Nothing",
    "Plugin": "CommandLine",
    "Pool": null,
    "Priority": 50,
    "Protected": false,
    "RequiredAssets": "",
    "ResumeOnCompleteDependencies": true,
    "ResumeOnDeletedDependencies": false,
    "ResumeOnFailedDependencies": false,
    "ScriptDependencies": "",
    "SecondaryPool": null,
    "Sequential": false,
    "SuppressEvents": false,
    "SynchronizeAllAuxiliaryFiles": false,
    "UserName": "michael",
    "IncludeEnvironment": false,
    "UseJobEnvironmentOnly": false,
    "Name": "BadSanta - Main - MoN_shot_workfileRendering_hero.blend - testing - BadSanta_test_44",
    // Deadline 10.2 Output Specifications:
    // - https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/manual-submission.html#output
    "OutputDirectory0": "/data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_44",
    // Not sure yet how to implement the directory only without specifying files
    // other than "" or null.
    "OutputFilename0": null,
    "OutputDirectory1": "/data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_44/Poster",
    "OutputFilename1": "Image####.png",
    "OutputDirectory2": "/data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_44/LineArt",
    "OutputFilename2": "api_022-01_192_0001_####.exr",
    "OutputDirectory3": "/data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_44/AnD",
    "OutputFilename3": "Image####.png",
    // Render Environment - Custom Environment Variables
    // - https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/environment.html
    "EnvironmentKeyValue0": "MOVIE_NIGHT_PROJECT=BadSanta",
    "EnvironmentKeyValue1": "BLENDER_USER_SCRIPTS=/home/michael/.local/share/AYON/addons/blender_1.1.9/ayon_blender/blender_addon",
    "EnvironmentKeyValue2": "AYON_SCREENSHOT=/data/share/projects/ayon/MovieNight/shot/publish/texture/textureBadSantaScreenshot/hero/MoN_shot_textureBadSantaScreenshot_hero.jpg",
    "EnvironmentKeyValue3": "AYON_DATE=/data/share/projects/ayon/MovieNight/shot/publish/texture/textureBadSantaDate/hero/MoN_shot_textureBadSantaDate_hero.png",
    "EnvironmentKeyValue4": "AYON_BARCODE=/data/share/projects/ayon/MovieNight/shot/publish/texture/textureBadSantaBarcode/hero/MoN_shot_textureBadSantaBarcode_hero.png",
    "EnvironmentKeyValue5": "AYON_POSTER=/data/share/projects/ayon/MovieNight/shot/publish/texture/textureBadSantaPoster/hero/MoN_shot_textureBadSantaPoster_hero.jpg",
    "EnvironmentKeyValue6": "RENDER_ROOT=/data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_44",
    "EnvironmentKeyValue7": "PYTHONPATH=/data/share/tools/AYON-deps/addons/core_1.9.12/ayon_core:/data/share/tools/AYON-deps/addons/core_1.9.12/ayon_core/vendor/python:/data/share/tools/AYON-deps/addons/aftereffects_0.3.7:/data/share/tools/AYON-deps/addons/applications_1.4.6:/data/share/tools/AYON-deps/addons/ayon_ocio_1.2.2:/data/share/tools/AYON-deps/addons/ayon_third_party_1.4.0:/data/share/tools/AYON-deps/addons/blender_1.1.9:/data/share/tools/AYON-deps/addons/celaction_0.2.5:/data/share/tools/AYON-deps/addons/cinema4d_0.2.0:/data/share/tools/AYON-deps/addons/clockify_0.2.2:/data/share/tools/AYON-deps/addons/core_1.9.12:/data/share/tools/AYON-deps/addons/deadline_0.7.3:/data/share/tools/AYON-deps/addons/equalizer_0.2.1:/data/share/tools/AYON-deps/addons/flame_1.4.3:/data/share/tools/AYON-deps/addons/fusion_0.4.2:/data/share/tools/AYON-deps/addons/harmony_0.5.4:/data/share/tools/AYON-deps/addons/hiero_0.6.3:/data/share/tools/AYON-deps/addons/houdini_0.10.7:/data/share/tools/AYON-deps/addons/kitsu_1.2.7:/data/share/tools/AYON-deps/addons/marvelous_designer_1.1.3:/data/share/tools/AYON-deps/addons/max_0.5.1:/data/share/tools/AYON-deps/addons/maya_0.6.12:/data/share/tools/AYON-deps/addons/mocha_1.1.0:/data/share/tools/AYON-deps/addons/motionbuilder_0.2.1:/data/share/tools/AYON-deps/addons/nuke_0.4.15:/data/share/tools/AYON-deps/addons/openrv_1.2.3:/data/share/tools/AYON-deps/addons/photoshop_0.4.7:/data/share/tools/AYON-deps/addons/premiere_0.2.3:/data/share/tools/AYON-deps/addons/resolve_0.6.3:/data/share/tools/AYON-deps/addons/silhouette_0.2.2:/data/share/tools/AYON-deps/addons/sitesync_1.3.2:/data/share/tools/AYON-deps/addons/slack_1.3.1:/data/share/tools/AYON-deps/addons/substancedesigner_0.2.1:/data/share/tools/AYON-deps/addons/substancepainter_0.3.6:/data/share/tools/AYON-deps/addons/timers_manager_0.2.0:/data/share/tools/AYON-deps/addons/traypublisher_0.4.5:/data/share/tools/AYON-deps/addons/tvpaint_0.4.3:/data/share/tools/AYON-deps/addons/unreal_0.4.0:/data/share/tools/AYON-deps/addons/zbrush_0.4.1:/data/share/tools/AYON-deps/dependency_packages/ayon_2609041250_linux-rocky9.zip/dependencies",
    "EnvironmentKeyValue8": "MOVIE_NIGHT_BLEND_FILE=/data/share/projects/ayon/MovieNight/shot/publish/workfile/workfileRendering/hero/MoN_shot_workfileRendering_hero.blend",
    "EnvironmentKeyValue9": "SHELL=/bin/bash",
    "EnvironmentKeyValue10": "MOVIE_NIGHT_PY_SCRIPT=/data/share/projects/ayon/MovieNight/shot/work/rendering/.loom/tmp.f4OTOqZX2k.py",
    "EnvironmentKeyValue11": "FLAKE_PROD_APP=github:michimussato/flake-prod#blender-4-4-3-app-xvfb",
    "EnvironmentKeyValue12": "RESOLUTION_PERCENTAGE=200",
    "EnvironmentKeyValue13": "SAMPLES=24",
    "EnvironmentKeyValue14": "DENOISER_ENABLE=1",
    "EnvironmentKeyValue15": "MOTION_BLUR_ENABLE=0"
  },
  "PluginInfo": {
    // A duckduckgo AI summary:
    // In Deadline’s Command Line plugin, enter environment variables 
    // in the job’s Environment settings; they are applied to the 
    // rendering process, not parsed from the Arguments field as 
    // environment assignments. 
    // Arguments are passed to the executable, 
    // and shell-style variable expansion works only when 
    // Execute In Shell is enabled and the selected shell supports it.
    // - [ ] is there a non-shell-style pattern for variable expansion?
    //
    // How to use my preferred SHELL?
    // - https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/app-command-line.html#faq
    //   -> either declare the absolute path to the shell in the 
    //      command list such as: /bin/sh args or ensure the 
    //      environment variable $SHELL is set correctly at 
    //      execution time.
    "Executable": "",
    "Arguments": "/root/.nix-profile/bin/nix run ${FLAKE_PROD_APP} -- --background ${MOVIE_NIGHT_BLEND_FILE} --python ${MOVIE_NIGHT_PY_SCRIPT} --frame-start <STARTFRAME>",
    "ShellExecute": true,
    "Shell": "default",
    // An old way example for reference (pre-nix, using Rez wrappers):
    // "Arguments": "--enable-autoexec --background '/data/share/projects/ayon/MovieNight/shot/work/rendering/MoN_shot_rendering_v044_4-4-3.blend' --render-output '/data/share/AWSPortalRoot1/out/Test Production/Shot/SH030/Rendering/148/raw/MoN_shot_rendering_v044_4-4-3.####.exr' --render-format EXR --engine CYCLES --frame-start <STARTFRAME> --frame-end <ENDFRAME> --threads 0 --render-anim -- --cycles-print-stats",
    // "Executable": "/data/share/rez-packages/packages/blender/4.4.3/blender"
  }
}
```

```shell
curl \
    --location \
    --json @deadline_job_info.json \
    http://deadline-webservice-runner-10-2.meemoo.lan:8899/api/jobs
```

##### Child Job

`deadline_job_info_child.json`:

```json5
{
  "AuxFiles": [],
  "IdOnly": false,
  "JobInfo": {
    "BatchName": "Batch: Movie Night - BadSanta_test_42 - rendering - 0_1001-1059_0",
    "ChunkSize": 1,
    "Comment": "Movie Night Farm Test",
    "ConcurrentTasks": 1,
    "Department": "",
    "ForceReloadPlugin": true,
    "FrameDependencyOffsetEnd": 0,
    "FrameDependencyOffsetStart": 0,
    // This example is a command that will have to run
    // only ONE TIME once the parent job was finished.
    // If a child job has to run tasks on every individual 
    // frame of the parent job, set the frame accordingly
    "Frames": "1",
    "Group": null,
    // InitialStatus can be set to "Active"
    // and it will be displayed as "Pending"
    // as long as the parent Job has not 
    // been finished based on the 
    // dependency constraints
    "InitialStatus": "Active",
    "IsFrameDependent": false,
    // Set all parent dependencies here
    // Let's assume, the above Main Job
    // resulted int the _id 6b16a362916decdb9ac7562d
    "JobDependencies": "6b16a362916decdb9ac7562d",
    // Set the completedness value of the parent job
    // before the status of this job is changed from
    // "Pending" to "Active"
    "JobDependencyPercentage": 100,
    "LimitConcurrentTasksToNumberOfCpus": true,
    "MachineName": "lenovo",
    "OnJobComplete": "Nothing",
    "Plugin": "CommandLine",
    "Pool": null,
    "Priority": 60,
    "Protected": false,
    "RequiredAssets": "",
    "ResumeOnCompleteDependencies": true,
    "ResumeOnDeletedDependencies": false,
    "ResumeOnFailedDependencies": false,
    "ScriptDependencies": "",
    "SecondaryPool": null,
    "Sequential": false,
    "SuppressEvents": false,
    "SynchronizeAllAuxiliaryFiles": false,
    "UserName": "michael",
    "IncludeEnvironment": false,
    "UseJobEnvironmentOnly": false,
    "Name": "BadSanta - Gif (mkdir - test2) - MoN_shot_workfileRendering_hero.blend - testing - BadSanta_test_42",
    "OutputDirectory0": "/data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_42/gif",
    "OutputFilename0": "MoN_shot_renderRendering_mkdir_test2.gif",
    "EnvironmentKeyValue0": "MOVIE_NIGHT_PROJECT=BadSanta",
    "EnvironmentKeyValue1": "SHELL=/bin/bash",
    "EnvironmentKeyValue2": "INPUT=/data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_42/Poster/Image*.png",
    "EnvironmentKeyValue3": "OUTPUT=/data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_42/gif2_mkdir/MoN_shot_renderRendering_mkdir_test2.gif"
  },
  "PluginInfo": {
    "Executable": "",
    // This example uses `-pattern_type glob` which is a feature that
    // is only available in more recent versions of ffmpeg.
    // For those older versions, a working equivalent command might look as follows:
    // "Arguments": "mkdir -p $(dirname ${OUTPUT}) && /usr/bin/ffmpeg -framerate 24 -start_number 1001 -i ${INPUT} -sws_dither a_dither -y ${OUTPUT}"
    // while the value of INPUT would be:
    // "EnvironmentKeyValue2": "INPUT=/data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_44/Poster/Image%04d.png"
    "Arguments": "mkdir -p $(dirname ${OUTPUT}) && /root/.nix-profile/bin/nix run nixpkgs/release-26.05#ffmpeg -- -framerate 24 -pattern_type glob -i <QUOTE>${INPUT}<QUOTE> -sws_dither a_dither -y <QUOTE>${OUTPUT}<QUOTE>",
    "ShellExecute": true,
    "Shell": "default"
  }
}
```

```shell
curl \
    --location \
    --json @deadline_job_info_child.json \
    http://deadline-webservice-runner-10-2.meemoo.lan:8899/api/jobs
```

#### JobPlugin: CommandScript

This does not seem to work as expected: just run a script.
The idea seems to be that we can submit multiple lines of
single commands where each line will be broken out into 
a single task. So, a line in a CommandScript is a 
self-contained task.

A working example:

Commands to Execute:
```
ls -al /root;
ls -al /etc;
ls -al /var/lib;
```

Will result in three tasks.
Result Task 0:
```
2026-12-08 12:23:09:  0: INFO: Execute in Shell: True
2026-12-08 12:23:09:  0: INFO: Command: ls -al /root;
2026-12-08 12:23:09:  0: INFO: Invoking: Managed Shell Process
2026-12-08 12:23:09:  0: INFO: Stdout Redirection Enabled: True
2026-12-08 12:23:09:  0: INFO: Asynchronous Stdout Enabled: False
2026-12-08 12:23:09:  0: INFO: Stdout Handling Enabled: True
2026-12-08 12:23:09:  0: INFO: Popup Handling Enabled: True
2026-12-08 12:23:09:  0: INFO: QT Popup Handling Enabled: False
2026-12-08 12:23:09:  0: INFO: WindowsForms10.Window.8.app.* Popup Handling Enabled: False
2026-12-08 12:23:09:  0: INFO: Using Process Tree: True
2026-12-08 12:23:09:  0: INFO: Hiding DOS Window: True
2026-12-08 12:23:09:  0: INFO: Creating New Console: False
2026-12-08 12:23:09:  0: INFO: Running as user: root
2026-12-08 12:23:09:  0: INFO: Executable: "/bin/sh"
2026-12-08 12:23:09:  0: INFO: Argument: -c "ls -al /root;"
2026-12-08 12:23:09:  0: INFO: Full Command: "/bin/sh" -c "ls -al /root;"
2026-12-08 12:23:09:  0: INFO: Startup Directory: "/bin"
2026-12-08 12:23:09:  0: INFO: Process Priority: BelowNormal
2026-12-08 12:23:09:  0: INFO: Process Affinity: default
2026-12-08 12:23:09:  0: INFO: Process is now running
2026-12-08 12:23:09:  0: STDOUT: total 48
2026-12-08 12:23:09:  0: STDOUT: drwx------ 1 root root 4096 Dec  4 10:40 .
2026-12-08 12:23:09:  0: STDOUT: drwxr-xr-x 1 root root 4096 Dec  4 10:39 ..
2026-12-08 12:23:09:  0: STDOUT: -rw-r--r-- 1 root root  571 Apr 10  2021 .bashrc
2026-12-08 12:23:09:  0: STDOUT: drwxr-xr-x 1 root root 4096 Dec  4 12:06 .cache
[...]
2026-12-08 12:23:09:  0: STDOUT: drwxr-xr-x 3 root root 4096 Dec  4 10:39 Thinkbox
2026-12-08 12:23:10:  0: INFO: Process exit code: 0
2026-12-08 12:23:10:  0: INFO: Command returned: 0
2026-12-08 12:23:10:  0: Done executing plugin command of type 'Render Task'
```

Result Task 1:
```
2026-12-08 12:23:10:  0: INFO: Execute in Shell: True
2026-12-08 12:23:10:  0: INFO: Command: ls -al /etc;
2026-12-08 12:23:10:  0: INFO: Invoking: Managed Shell Process
2026-12-08 12:23:10:  0: INFO: Stdout Redirection Enabled: True
2026-12-08 12:23:10:  0: INFO: Asynchronous Stdout Enabled: False
2026-12-08 12:23:10:  0: INFO: Stdout Handling Enabled: True
2026-12-08 12:23:10:  0: INFO: Popup Handling Enabled: True
2026-12-08 12:23:10:  0: INFO: QT Popup Handling Enabled: False
2026-12-08 12:23:10:  0: INFO: WindowsForms10.Window.8.app.* Popup Handling Enabled: False
2026-12-08 12:23:10:  0: INFO: Using Process Tree: True
2026-12-08 12:23:10:  0: INFO: Hiding DOS Window: True
2026-12-08 12:23:10:  0: INFO: Creating New Console: False
2026-12-08 12:23:10:  0: INFO: Running as user: root
2026-12-08 12:23:10:  0: INFO: Executable: "/bin/sh"
2026-12-08 12:23:10:  0: INFO: Argument: -c "ls -al /etc;"
2026-12-08 12:23:10:  0: INFO: Full Command: "/bin/sh" -c "ls -al /etc;"
2026-12-08 12:23:10:  0: INFO: Startup Directory: "/bin"
2026-12-08 12:23:10:  0: INFO: Process Priority: BelowNormal
2026-12-08 12:23:10:  0: INFO: Process Affinity: default
2026-12-08 12:23:10:  0: INFO: Process is now running
2026-12-08 12:23:10:  0: STDOUT: total 432
2026-12-08 12:23:10:  0: STDOUT: drwxr-xr-x 1 root root    4096 Dec  5 11:32 .
2026-12-08 12:23:10:  0: STDOUT: drwxr-xr-x 1 root root    4096 Dec  5 11:32 ..
2026-12-08 12:23:10:  0: STDOUT: -rw------- 1 root root       0 Aug 24 00:00 .pwd.lock
2026-12-08 12:23:10:  0: STDOUT: drwxr-xr-x 7 root root    4096 Nov 29 23:35 X11
[...]
2026-12-08 12:23:10:  0: STDOUT: -rw-r--r-- 1 root root     161 Nov 29 23:35 zshrc
2026-12-08 12:23:11:  0: INFO: Process exit code: 0
2026-12-08 12:23:11:  0: INFO: Command returned: 0
2026-12-08 12:23:11:  0: Done executing plugin command of type 'Render Task'
```

Result Task 2:
```
2026-12-08 12:23:14:  0: INFO: Execute in Shell: True
2026-12-08 12:23:14:  0: INFO: Command: ls -al /var/lib;
2026-12-08 12:23:14:  0: INFO: Invoking: Managed Shell Process
2026-12-08 12:23:14:  0: INFO: Stdout Redirection Enabled: True
2026-12-08 12:23:14:  0: INFO: Asynchronous Stdout Enabled: False
2026-12-08 12:23:14:  0: INFO: Stdout Handling Enabled: True
2026-12-08 12:23:14:  0: INFO: Popup Handling Enabled: True
2026-12-08 12:23:14:  0: INFO: QT Popup Handling Enabled: False
2026-12-08 12:23:14:  0: INFO: WindowsForms10.Window.8.app.* Popup Handling Enabled: False
2026-12-08 12:23:14:  0: INFO: Using Process Tree: True
2026-12-08 12:23:14:  0: INFO: Hiding DOS Window: True
2026-12-08 12:23:14:  0: INFO: Creating New Console: False
2026-12-08 12:23:14:  0: INFO: Running as user: root
2026-12-08 12:23:14:  0: INFO: Executable: "/bin/sh"
2026-12-08 12:23:14:  0: INFO: Argument: -c "ls -al /var/lib;"
2026-12-08 12:23:14:  0: INFO: Full Command: "/bin/sh" -c "ls -al /var/lib;"
2026-12-08 12:23:14:  0: INFO: Startup Directory: "/bin"
2026-12-08 12:23:14:  0: INFO: Process Priority: BelowNormal
2026-12-08 12:23:14:  0: INFO: Process Affinity: default
2026-12-08 12:23:14:  0: INFO: Process is now running
2026-12-08 12:23:14:  0: STDOUT: total 52
2026-12-08 12:23:14:  0: STDOUT: drwxr-xr-x 1 root root 4096 Dec  5 11:25 .
2026-12-08 12:23:14:  0: STDOUT: drwxr-xr-x 1 root root 4096 Aug 24 00:00 ..
2026-12-08 12:23:14:  0: STDOUT: drwxr-xr-x 3 root root 4096 Dec  5 11:25 Thinkbox
2026-12-08 12:23:14:  0: STDOUT: drwxr-xr-x 1 root root 4096 Dec  3 11:56 apt
[...]
2026-12-08 12:23:14:  0: STDOUT: drwxr-xr-x 2 root root 4096 Dec  3 11:28 xkb
2026-12-08 12:23:15:  0: INFO: Process exit code: 0
2026-12-08 12:23:15:  0: INFO: Command returned: 0
2026-12-08 12:23:15:  0: Done executing plugin command of type 'Render Task'
```

##### Aux Files

- [x] Will the aux files have to live in for the workers accessible location?
  - Yes

The script file will eventually be placed onto the workers:
```
root@minion01:/opt/Thinkbox# cat /var/lib/Thinkbox/Deadline10/workers/minion01-deadline-10-2-worker/jobsData/6b17f6a7be394f96b43b07f7/commandsfile.txt 
ls -al /root;
ls -al /etc;
ls -al /var/lib;
```

##### Job Files

`deadline_job_info_CommandScript.json`:

```json
{
  "AuxFiles": [
    "/globally/accessible/script.txt"
  ],
  "IdOnly": false,
  "JobInfo": {
    "BatchName": "Script.txt",
    "ChunkSize": 1,
    "Comment": "Testing",
    "ConcurrentTasks": 1,
    "Department": "",
    "ForceReloadPlugin": true,
    "FrameDependencyOffsetEnd": 0,
    "FrameDependencyOffsetStart": 0,
    // A stepped frames example:
    // - every 16th
    // - every 8th
    // - every 4th
    // - every 2nd
    // - every 1
    // from 1001-1059
    // would result in the following specification:
    // "Frames": "1001-1059x16,1001-1059x8,1001-1059x4,1001-1059x2,1001-1059x1"
    // Resources:
    // - https://awsthinkbox.zendesk.com/hc/en-us/articles/4990282337303-Frame-List-Formatting-Options-Feb-18-2016
    // - https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/job-submitting.html#frame-list-ref-label
    "Frames": "1",
    "Group": null,
    "InitialStatus": "Suspended",
    "IsFrameDependent": false,
    "JobDependencies": "",
    "JobDependencyPercentage": -1,
    "LimitConcurrentTasksToNumberOfCpus": true,
    "MachineName": "lenovo",
    "OnJobComplete": "Nothing",
    "Plugin": "CommandScript",
    "Pool": null,
    "Priority": 50,
    "Protected": false,
    "RequiredAssets": "",
    "ResumeOnCompleteDependencies": true,
    "ResumeOnDeletedDependencies": false,
    "ResumeOnFailedDependencies": false,
    "ScriptDependencies": "",
    "SecondaryPool": null,
    "Sequential": false,
    "SuppressEvents": false,
    "SynchronizeAllAuxiliaryFiles": false,
    "UserName": "michael",
    "IncludeEnvironment": false,
    "UseJobEnvironmentOnly": false,
    "Name": "Script.txt Testing"
  },
  "PluginInfo": {
    // A duckduckgo AI summary:
    // In Deadline’s Command Line plugin, enter environment variables 
    // in the job’s Environment settings; they are applied to the 
    // rendering process, not parsed from the Arguments field as 
    // environment assignments. 
    // Arguments are passed to the executable, 
    // and shell-style variable expansion works only when 
    // Execute In Shell is enabled and the selected shell supports it.
    // - [ ] is there a non-shell-style pattern for variable expansion?
    //
    // How to use my preferred SHELL?
    // - https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/manual/app-command-line.html#faq
    //   -> either declare the absolute path to the shell in the 
    //      command list such as: /bin/sh args or ensure the 
    //      environment variable $SHELL is set correctly at 
    //      execution time.
    "StartupDirectory": "/root",
    // "Arguments": "/root/.nix-profile/bin/nix run ${FLAKE_PROD_APP} -- --background ${MOVIE_NIGHT_BLEND_FILE} --python ${MOVIE_NIGHT_PY_SCRIPT} --frame-start <STARTFRAME>",
    "ShellExecute": true,
    "Shell": "default",
    "SingleFramesOnly": true
    // An old way example for reference (pre-nix, using Rez wrappers):
    // "Arguments": "--enable-autoexec --background '/data/share/projects/ayon/MovieNight/shot/work/rendering/MoN_shot_rendering_v044_4-4-3.blend' --render-output '/data/share/AWSPortalRoot1/out/Test Production/Shot/SH030/Rendering/148/raw/MoN_shot_rendering_v044_4-4-3.####.exr' --render-format EXR --engine CYCLES --frame-start <STARTFRAME> --frame-end <ENDFRAME> --threads 0 --render-anim -- --cycles-print-stats",
    // "Executable": "/data/share/rez-packages/packages/blender/4.4.3/blender"
  }
}
```

```shell
curl \
    --location \
    --json @deadline_job_info.json \
    http://deadline-webservice-runner-10-2.meemoo.lan:8899/api/jobs
```

---

How can we mark a task/job as failed after x attempts were not successful?
- Override Job Error Limit?
- Override Task Error Limit? <- Probably this one

[jobplugin-commandscript]: #jobplugin-commandscript