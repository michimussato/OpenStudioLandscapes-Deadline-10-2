[![ Logo OpenStudioLandscapes ](https://github.com/michimussato/OpenStudioLandscapes/raw/main/media/images/logo128.png)](https://github.com/michimussato/OpenStudioLandscapes)

***

1. [Feature: OpenStudioLandscapes-Deadline-10-2](#feature-openstudiolandscapes-deadline-10-2)
   1. [Brief](#brief)
   2. [Clone](#clone)
      1. [Clone and Install](#clone-and-install)
      2. [Uninstall](#uninstall)
   3. [Configure](#configure)
      1. [Default Configuration](#default-configuration)
   4. [Local Development/Unit Testing/Debugging](#local-developmentunit-testingdebugging)
2. [External Resources](#external-resources)
   1. [Get Deadline](#get-deadline)
      1. [Get Deadline 10.2](#get-deadline-102)
      2. [Instructions](#instructions)
   2. [Documentation](#documentation)
      1. [User Manual](#user-manual)
      2. [Scripting Reference](#scripting-reference)
      3. [Python Reference](#python-reference)
      4. [Information on Usage Based Licensing (UBL)](#information-on-usage-based-licensing-ubl)
   3. [Known Issues](#known-issues)
      1. [Could not find the Qt platform plugin "wayland"](#could-not-find-the-qt-platform-plugin-wayland)
3. [Community](#community)

***

This `README.md` was dynamically created with [OpenStudioLandscapesUtil-ReadmeGenerator](https://github.com/michimussato/OpenStudioLandscapesUtil-ReadmeGenerator).

***

# Feature: OpenStudioLandscapes-Deadline-10-2

## Brief

This is an extension to the OpenStudioLandscapes ecosystem. The full documentation of OpenStudioLandscapes is available [here](https://github.com/michimussato/OpenStudioLandscapes).

> [!NOTE]
> 
> You feel like writing your own Feature? Go and check out the 
> [OpenStudioLandscapes-Template](https://github.com/michimussato/OpenStudioLandscapes-Template).

## Clone

Clone this repository into `OpenStudioLandscapes/.features` (assuming the current working directory to be the Git repository root `./OpenStudioLandscapes`):

```shell
# cd OpenStudioLandscapes
source .venv/bin/activate
openstudiolandscapes clone-feature --repo=https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2.git
deactivate
# Check the resulting console output for installation instructions
```

If Feature repository was cloned locally already:

```shell
# cd OpenStudioLandscapes
source .venv/bin/activate
pip install --editable ./.features/<Feature>
deactivate
# Check the resulting console output for installation instructions
```

### Clone and Install

```shell
# cd OpenStudioLandscapes
source .venv/bin/activate
openstudiolandscapes clone-feature --repo=https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2.git --install
deactivate
```

### Uninstall

```shell
# cd OpenStudioLandscapes
source .venv/bin/activate
pip uninstall OpenStudioLandscapes-Deadline-10-2
deactivate
```

For more info on `pip` see [VCS Support of `pip`](https://pip.pypa.io/en/stable/topics/vcs-support/).

## Configure

OpenStudioLandscapes will search for a local config store. The default location is `~/.config/OpenStudioLandscapes/config-store/` but you can specify a different location if you need to.

> [!TIP]
> 
> To specify a config store location different from
> the default location, check out the OpenStudioLandscapes 
> [CLI Section](https://github.com/michimussato/OpenStudioLandscapes#cli)
> to find out how to do that.

A local config store location will be created if it doesn't exist, together with the `config.yml` files for each individual Feature.

> [!TIP]
> 
> The config store root will be initialized as a local Git
> controlled repository. This makes it easy to track changes
> you made to the `config.yml`.

The following settings are available in `OpenStudioLandscapes-Deadline-10-2` and are based on [`OpenStudioLandscapes-Deadline-10-2/tree/main/src/OpenStudioLandscapes/Deadline_10_2/config/models.py`](https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2/tree/main/src/OpenStudioLandscapes/Deadline_10_2/config/models.py).

### Default Configuration

<details open>
<summary><code>config.yml</code></summary>


```yaml
apt_packages:
  default:
  - bzip2
  items: {}
  title: Apt Packages
  type: array
compose_scope:
  default: default
  examples:
  - default
  - license_server
  - worker
  title: Compose Scope
  type: string
deadline_10_2_APPLICATION_STARTUP_PORT:
  default: 17006
  exclusiveMinimum: 0
  title: Deadline 10 2 Application Startup Port
  type: integer
deadline_10_2_AUTO_CONFIGURATION_PORT:
  default: 17001
  exclusiveMinimum: 0
  title: Deadline 10 2 Auto Configuration Port
  type: integer
deadline_10_2_DEFAULT_DBPATH_CONTAINER:
  default: /data/db
  format: path
  title: Deadline 10 2 Default Dbpath Container
  type: string
deadline_10_2_DISABLE_LOCAL_PULSE:
  default: false
  title: Deadline 10 2 Disable Local Pulse
  type: boolean
deadline_10_2_DISABLE_LOCAL_WORKER:
  default: true
  title: Deadline 10 2 Disable Local Worker
  type: boolean
deadline_10_2_LAUNCHER_LISTENING_PORT:
  default: 17000
  exclusiveMinimum: 0
  title: Deadline 10 2 Launcher Listening Port
  type: integer
deadline_10_2_LICENSE_FORWARDER_LISTENING_PORT:
  default: 17003
  exclusiveMinimum: 0
  title: Deadline 10 2 License Forwarder Listening Port
  type: integer
deadline_10_2_ME_CONFIG_BASICAUTH_PASSWORD:
  default: web
  title: Deadline 10 2 Me Config Basicauth Password
  type: string
deadline_10_2_ME_CONFIG_BASICAUTH_USERNAME:
  default: web
  title: Deadline 10 2 Me Config Basicauth Username
  type: string
deadline_10_2_ME_CONFIG_MONGODB_PORT:
  default: 21017
  exclusiveMinimum: 0
  title: Deadline 10 2 Me Config Mongodb Port
  type: integer
deadline_10_2_ME_CONFIG_MONGODB_SERVER:
  default: mongodb-10-2
  title: Deadline 10 2 Me Config Mongodb Server
  type: string
deadline_10_2_ME_CONFIG_MONGODB_URL:
  default: mongodb://admin:pass@localhost:21017/db?ssl=false
  title: Deadline 10 2 Me Config Mongodb Url
  type: string
deadline_10_2_ME_CONFIG_OPTIONS_EDITORTHEME:
  default: darcula
  title: Deadline 10 2 Me Config Options Editortheme
  type: string
deadline_10_2_MONGODB_INSIDE_CONTAINER:
  default: false
  title: Deadline 10 2 Mongodb Inside Container
  type: boolean
deadline_10_2_MONGO_DB_HOST:
  default: mongodb-10-2
  title: Deadline 10 2 Mongo Db Host
  type: string
deadline_10_2_MONGO_DB_NAME:
  default: deadline10db
  title: Deadline 10 2 Mongo Db Name
  type: string
deadline_10_2_MONGO_DB_PORT_CONTAINER:
  default: 21017
  exclusiveMinimum: 0
  title: Deadline 10 2 Mongo Db Port Container
  type: integer
deadline_10_2_MONGO_DB_PORT_HOST:
  default: 21017
  exclusiveMinimum: 0
  title: Deadline 10 2 Mongo Db Port Host
  type: integer
deadline_10_2_MONGO_EXPRESS_PORT_CONTAINER:
  default: 8081
  exclusiveMinimum: 0
  title: Deadline 10 2 Mongo Express Port Container
  type: integer
deadline_10_2_MONGO_EXPRESS_PORT_HOST:
  default: 8181
  exclusiveMinimum: 0
  title: Deadline 10 2 Mongo Express Port Host
  type: integer
deadline_10_2_RCS_HTTP_PORT_CONTAINER:
  default: 8888
  exclusiveMinimum: 0
  title: Deadline 10 2 Rcs Http Port Container
  type: integer
deadline_10_2_RCS_HTTP_PORT_HOST:
  default: 8888
  exclusiveMinimum: 0
  title: Deadline 10 2 Rcs Http Port Host
  type: integer
deadline_10_2_SLAVE_STARTUP_PORT:
  default: 17003
  exclusiveMinimum: 0
  title: Deadline 10 2 Slave Startup Port
  type: integer
deadline_10_2_WEBSERVICE_HTTP_PORT_CONTAINER:
  default: 8899
  exclusiveMinimum: 0
  title: Deadline 10 2 Webservice Http Port Container
  type: integer
deadline_10_2_WEBSERVICE_HTTP_PORT_HOST:
  default: 8899
  exclusiveMinimum: 0
  title: Deadline 10 2 Webservice Http Port Host
  type: integer
deadline_10_2_database_install_destination:
  default: '{DOT_LANDSCAPES}/{LANDSCAPE}/{FEATURE}/data/opt/Thinkbox/DeadlineDatabase10'
  format: path
  title: Deadline 10 2 Database Install Destination
  type: string
deadline_10_2_installer_aws_portal_link:
  default: <NOT_SET__CHANGE_ME>
  description: The full path to the downloaded `AWSPortalLink-1.2.x.x-linux-x64-installer.run`
    file. The installer itself is not part of this Feature. For more information,
    see https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2?tab=readme-ov-file#get-deadline
  format: path
  title: Deadline 10 2 Installer Aws Portal Link
  type: string
deadline_10_2_installer_deadline_client:
  default: <NOT_SET__CHANGE_ME>
  description: The full path to the downloaded `DeadlineClient-10.2.x.x-linux-x64-installer.run`
    file. The installer itself is not part of this Feature. For more information,
    see https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2?tab=readme-ov-file#get-deadline
  format: path
  title: Deadline 10 2 Installer Deadline Client
  type: string
deadline_10_2_installer_deadline_repository:
  default: <NOT_SET__CHANGE_ME>
  description: The full path to the downloaded `DeadlineRepository-10.2.x.x-linux-x64-installer.run`
    file. The installer itself is not part of this Feature. For more information,
    see https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2?tab=readme-ov-file#get-deadline
  format: path
  title: Deadline 10 2 Installer Deadline Repository
  type: string
deadline_10_2_mongodb_docker_image:
  default: docker.io/mongodb/mongodb-community-server:4.4-ubuntu2004
  title: Deadline 10 2 Mongodb Docker Image
  type: string
deadline_10_2_repository_install_destination:
  default: '{DOT_LANDSCAPES}/{LANDSCAPE}/{FEATURE}/data/opt/Thinkbox/DeadlineRepository10'
  description: For an OverlayFS, this is the lowest (read-only) lowerdir.
  format: path
  title: Deadline 10 2 Repository Install Destination
  type: string
deadline_10_2_repository_work_dir:
  default: '{DOT_LANDSCAPES}/{LANDSCAPE}/{FEATURE}/data/opt/Thinkbox/DeadlineRepository10'
  description: If not using OverlayFS, this is usually the same value as deadline_10_2_repository_install_destination.
    If the repository resides on an OverlayFS, this is the resulting mount point of
    the overlay.
  format: path
  title: Deadline 10 2 Repository Work Dir
  type: string
docker_compose:
  default: '{DOT_LANDSCAPES}/{LANDSCAPE}/{FEATURE}/docker_compose/docker-compose.yml'
  description: The path to the `docker-compose.yml` file.
  format: path
  title: Docker Compose
  type: string
enabled:
  default: false
  description: Not enabled by default because this Feature has some basic requirements,
    such as the installers.
  title: Enabled
  type: boolean
env:
  additionalProperties: true
  title: Env
  type: object
feature_name:
  default: OpenStudioLandscapes-Deadline-10-2
  title: Feature Name
  type: string
group_name:
  default: OpenStudioLandscapes_Deadline_10_2
  title: Group Name
  type: string
key_prefixes:
  default:
  - OpenStudioLandscapes_Deadline_10_2
  items:
    type: string
  title: Key Prefixes
  type: array
local_bind_volumes:
  description: Here you can define Feature specific, arbitrary, absolute bind volume
    mappings.
  items:
    type: string
  title: Local Bind Volumes
  type: array
local_environment_variables:
  additionalProperties:
    type: string
  description: Here you can define Feature specific, arbitrary environment variables.
  title: Local Environment Variables
  type: object
pip_packages:
  default:
  - gazu[cli]
  items: {}
  title: Pip Packages
  type: array

```

</details>


## Local Development/Unit Testing/Debugging

This is for isolated development, unit testing and debugging. Instead of the [`OpenStudioLandscapes-Deadline-10-2/tree/main/src/OpenStudioLandscapes/Deadline_10_2/definitions.py`](https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2/tree/main/src/OpenStudioLandscapes/Deadline_10_2/definitions.py), the accompanying [`OpenStudioLandscapes-Deadline-10-2/tree/main/workspace.yaml`](https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2/tree/main/workspace.yaml) loads the [`OpenStudioLandscapes-Deadline-10-2/tree/main/src/OpenStudioLandscapes/Deadline_10_2/_definitions_with_upstream_specs.py`](https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2/tree/main/src/OpenStudioLandscapes/Deadline_10_2/_definitions_with_upstream_specs.py) which also contains [`AssetSpec`](https://release-1-9-13.archive.dagster-docs.io/api/dagster/assets#dagster.AssetSpec) definitions for upstream dependencies as [external assets](https://release-1-9-13.archive.dagster-docs.io/guides/build/assets/external-assets).

```shell
# cd ./.features/OpenStudioLandscapes-Deadline-10-2
python3.11 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip setuptools setuptools_scm wheel
pip install --editable .[dev]
dagster dev --workspace workspace.yaml
```

***

# External Resources

[![The Deadline Installers are not part of the `OpenStudioLandscapes-Deadline` Feature. You will have to download the installers manually before you can use this Feature. ](https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/_static/Product_Button_Deadline.png)](https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/index.html)

> [!IMPORTANT]
> 
> Disclaimer:
> 
> Deadline is in [**Maintenance Mode**](https://docs.thinkboxsoftware.com/products/deadline/10.4/1_User%20Manual/manual/maintenance-mode-faq.html).
> I try to avoid Deadline customization wherever possible (custom plugins and events for example).
> Instead, I want to lower the dependency to external (especially
> closed source) applications and migrate as many post-steps to
> free/open dependencies as possible (or dependencies I own - like
> [OpenStudioLandscapes-DagsterCodeLocation-ShotProcessor](https://github.com/michimussato/OpenStudioLandscapes-DagsterCodeLocation-ShotProcessor)).

## Get Deadline

- https://aws.amazon.com/thinkbox-deadline
- https://aws.amazon.com/media-services/thinkbox/

### Get Deadline 10.2

Deadline is free, however, an AWS account is required to access the download area as well as to use all Deadline Cloud features. Register here:

- [https://portal.aws.amazon.com/billing/signup](https://portal.aws.amazon.com/billing/signup)

Once logged in, you can download the Deadline tar archive from this website:

- [https://us-east-1.console.aws.amazon.com/deadlinecloud/home#/thinkbox](https://us-east-1.console.aws.amazon.com/deadlinecloud/home#/thinkbox)

If you prefer to just download Deadline and use it without any AWS Cloud features, here you can get the `tar` archive and the `sha256` directly:

- [https://thinkbox-installers.s3.us-west-2.amazonaws.com/Releases/Deadline/10.2/5_10.2.1.1/Deadline-10.2.1.1-linux-installers.tar](https://thinkbox-installers.s3.us-west-2.amazonaws.com/Releases/Deadline/10.2/5_10.2.1.1/Deadline-10.2.1.1-linux-installers.tar)
- [https://thinkbox-installers.s3.us-west-2.amazonaws.com/Releases/Deadline/10.2/5_10.2.1.1/Deadline-10.2.1.1-linux-installers.sha256](https://thinkbox-installers.s3.us-west-2.amazonaws.com/Releases/Deadline/10.2/5_10.2.1.1/Deadline-10.2.1.1-linux-installers.sha256)

### Instructions

Extract all contents for the `tar` archive to your local drive - for example to `~/Downloads/Deadline_10_2_Installers`.

```generic
$ tree ~/Downloads/Deadline_10_2_Installers
├── AWSPortalLink-1.2.1.0-linux-x64-installer.run
├── AWSPortalLink-1.2.1.0-linux-x64-installer.run.sig
├── DeadlineClient-10.2.1.1-linux-x64-installer.run
├── DeadlineClient-10.2.1.1-linux-x64-installer.run.sig
├── DeadlineRepository-10.2.1.1-linux-x64-installer.run
└── DeadlineRepository-10.2.1.1-linux-x64-installer.run.sig
```

Then, specify the full paths of the `*.run` files in the `config.yml` file (usually `~/.config/OpenStudioLandscapes/config-store/OpenStudioLandscapes-Deadline-10-2/config.yml` if not specified otherwise):

```yaml
# deadline_10_2_installer_aws_portal_link: REQUIRED (CHANGE_ME)
deadline_10_2_installer_aws_portal_link: "~/Downloads/Deadline_10_2_Installers/AWSPortalLink-1.2.1.0-linux-x64-installer.run"
# deadline_10_2_installer_deadline_client: REQUIRED (CHANGE_ME)
deadline_10_2_installer_deadline_client: "~/Downloads/Deadline_10_2_Installers/DeadlineClient-10.2.1.1-linux-x64-installer.run"
# deadline_10_2_installer_deadline_repository: REQUIRED (CHANGE_ME)
deadline_10_2_installer_deadline_repository: "~/Downloads/Deadline_10_2_Installers/DeadlineRepository-10.2.1.1-linux-x64-installer.run"
```

After doing so, you can enable the **OpenStudioLandscapes-Deadline-10-2** and **OpenStudioLandscapes-Deadline-10-2-Worker** Features in their `config.yml` files:

```yaml
enabled: true
```

## Documentation

### User Manual

- [https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/index.html](https://docs.thinkboxsoftware.com/products/deadline/10.2/1_User%20Manual/index.html)

### Scripting Reference

- [https://docs.thinkboxsoftware.com/products/deadline/10.2/2_Scripting%20Reference/index.html](https://docs.thinkboxsoftware.com/products/deadline/10.2/2_Scripting%20Reference/index.html)

### Python Reference

- [https://docs.thinkboxsoftware.com/products/deadline/10.2/3_Python%20Reference/index.html](https://docs.thinkboxsoftware.com/products/deadline/10.2/3_Python%20Reference/index.html)

### Information on Usage Based Licensing (UBL)

- [https://marketplace.thinkboxsoftware.com](https://marketplace.thinkboxsoftware.com)
- [https://awsthinkbox.zendesk.com/hc/en-us/articles/22883209044759-AWS-Deadline-Cloud-UBL-for-Deadline-10-on-AWS](https://awsthinkbox.zendesk.com/hc/en-us/articles/22883209044759-AWS-Deadline-Cloud-UBL-for-Deadline-10-on-AWS)

## Known Issues

### Could not find the Qt platform plugin "wayland"

#### Error Message

```generic
# $ /opt/Thinkbox/Deadline10/bin/deadlinemonitor
qt.qpa.plugin: Could not find the Qt platform plugin "wayland" in ""
This application failed to start because no Qt platform plugin could be initialized. Reinstalling the application may fix this problem.

Available platform plugins are: linuxfb, minimal, offscreen, vnc, webgl, xcb.

Aborted                    (core dumped) /opt/Thinkbox/Deadline10/bin/deadlinemonitor
```

#### Solution

```shell
export QT_QPA_PLATFORM=xcb
```

***

# Community

| Feature                                   | GitHub                                                                                                                                                 | Discord                                                                      |
| ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------- |
| OpenStudioLandscapes                      | [https://github.com/michimussato/OpenStudioLandscapes](https://github.com/michimussato/OpenStudioLandscapes)                                           | [# openstudiolandscapes-general](https://discord.gg/F6bDRWsHac)              |
| OpenStudioLandscapes-Ayon                 | [https://github.com/michimussato/OpenStudioLandscapes-Ayon](https://github.com/michimussato/OpenStudioLandscapes-Ayon)                                 | [# openstudiolandscapes-ayon](https://discord.gg/gd6etWAF3v)                 |
| OpenStudioLandscapes-Dagster              | [https://github.com/michimussato/OpenStudioLandscapes-Dagster](https://github.com/michimussato/OpenStudioLandscapes-Dagster)                           | [# openstudiolandscapes-dagster](https://discord.gg/jwB3DwmKvs)              |
| OpenStudioLandscapes-Deadline-10-2        | [https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2](https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2)               | [# openstudiolandscapes-deadline-10-2](https://discord.gg/p2UjxHk4Y3)        |
| OpenStudioLandscapes-Deadline-10-2-Worker | [https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2-Worker](https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2-Worker) | [# openstudiolandscapes-deadline-10-2-worker](https://discord.gg/ttkbfkzUmf) |
| OpenStudioLandscapes-Flamenco             | [https://github.com/michimussato/OpenStudioLandscapes-Flamenco](https://github.com/michimussato/OpenStudioLandscapes-Flamenco)                         | [# openstudiolandscapes-flamenco](https://discord.gg/EPrX5fzBCf)             |
| OpenStudioLandscapes-Flamenco-Worker      | [https://github.com/michimussato/OpenStudioLandscapes-Flamenco-Worker](https://github.com/michimussato/OpenStudioLandscapes-Flamenco-Worker)           | [# openstudiolandscapes-flamenco-worker](https://discord.gg/Sa2zFqSc4p)      |
| OpenStudioLandscapes-Grafana              | [https://github.com/michimussato/OpenStudioLandscapes-Grafana](https://github.com/michimussato/OpenStudioLandscapes-Grafana)                           | [# openstudiolandscapes-grafana](https://discord.gg/gEDQ8vJWDb)              |
| OpenStudioLandscapes-Kitsu                | [https://github.com/michimussato/OpenStudioLandscapes-Kitsu](https://github.com/michimussato/OpenStudioLandscapes-Kitsu)                               | [# openstudiolandscapes-kitsu](https://discord.gg/6cc6mkReJ7)                |
| OpenStudioLandscapes-LikeC4               | [https://github.com/michimussato/OpenStudioLandscapes-LikeC4](https://github.com/michimussato/OpenStudioLandscapes-LikeC4)                             | [# openstudiolandscapes-likec4](https://discord.gg/qAYYsKYF6V)               |
| OpenStudioLandscapes-OpenCue              | [https://github.com/michimussato/OpenStudioLandscapes-OpenCue](https://github.com/michimussato/OpenStudioLandscapes-OpenCue)                           | [# openstudiolandscapes-opencue](https://discord.gg/3DdCZKkVyZ)              |
| OpenStudioLandscapes-OpenCue-Worker       | [https://github.com/michimussato/OpenStudioLandscapes-OpenCue-Worker](https://github.com/michimussato/OpenStudioLandscapes-OpenCue-Worker)             | [# openstudiolandscapes-opencue-worker](https://discord.gg/n9fxxhHa3V)       |
| OpenStudioLandscapes-RustDeskServer       | [https://github.com/michimussato/OpenStudioLandscapes-RustDeskServer](https://github.com/michimussato/OpenStudioLandscapes-RustDeskServer)             | [# openstudiolandscapes-rustdeskserver](https://discord.gg/nJ8Ffd2xY3)       |
| OpenStudioLandscapes-Syncthing            | [https://github.com/michimussato/OpenStudioLandscapes-Syncthing](https://github.com/michimussato/OpenStudioLandscapes-Syncthing)                       | [# openstudiolandscapes-syncthing](https://discord.gg/upb9MCqb3X)            |
| OpenStudioLandscapes-Template             | [https://github.com/michimussato/OpenStudioLandscapes-Template](https://github.com/michimussato/OpenStudioLandscapes-Template)                         | [# openstudiolandscapes-template](https://discord.gg/J59GYp3Wpy)             |
| OpenStudioLandscapes-VERT                 | [https://github.com/michimussato/OpenStudioLandscapes-VERT](https://github.com/michimussato/OpenStudioLandscapes-VERT)                                 | [# openstudiolandscapes-vert](https://discord.gg/EPrX5fzBCf)                 |
| OpenStudioLandscapes-filebrowser          | [https://github.com/michimussato/OpenStudioLandscapes-filebrowser](https://github.com/michimussato/OpenStudioLandscapes-filebrowser)                   | [# openstudiolandscapes-filebrowser](https://discord.gg/stzNsZBmwk)          |
| OpenStudioLandscapes-n8n                  | [https://github.com/michimussato/OpenStudioLandscapes-n8n](https://github.com/michimussato/OpenStudioLandscapes-n8n)                                   | [# openstudiolandscapes-n8n](https://discord.gg/yFYrG999wE)                  |

To follow up on the previous LinkedIn publications, visit:

- [OpenStudioLandscapes on LinkedIn](https://www.linkedin.com/company/106731439/).
- [Search for tag #OpenStudioLandscapes on LinkedIn](https://www.linkedin.com/search/results/all/?keywords=%23openstudiolandscapes).

***

Last changed: **2026-10-25 20:34:35 UTC**

Known Issues

```
mongodb-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer                           | Warning: File MONGO_INITDB_ROOT_USERNAME_FILE is deprecated. Use MONGODB_INITDB_ROOT_USERNAME_FILE instead.
mongodb-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer                           | Warning: File MONGO_INITDB_ROOT_PASSWORD_FILE is deprecated. Use MONGODB_INITDB_ROOT_PASSWORD_FILE instead.
mongodb-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer                           | Traceback (most recent call last):
mongodb-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer                           |   File "/usr/local/bin/docker-entrypoint.py", line 637, in <module>
mongodb-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer                           |     subprocess.run(get_final_command_line_args(), check=True)
mongodb-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer                           |   File "/usr/lib/python3.8/subprocess.py", line 516, in run
mongodb-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer                           |     raise CalledProcessError(retcode, process.args,
mongodb-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer                           | subprocess.CalledProcessError: Command '['/usr/bin/mongod', '--port', '21017', '--dbpath', '/data/db', '--bind_ip_all', '--noauth', '--storageEngine', 'wiredTiger', '--tlsMode', 'disabled']' returned non-zero exit status 100.
```

```shell
sudo chown -R $(id -u):$(id -g) DeadlineDatabase10
```

# Example: Submit Job to Deadline

## Payload

```json
{
  "AuxFiles": [],
  "IdOnly": false,
  "JobInfo": {
    "BatchName": "Batch: Test Production - SH030 - 0_1001-1059_0 - Rendering - MoN_shot_rendering_v044_4-4-3.blend - 148 - blender",
    "ChunkSize": 1,
    "Comment": "Movie Night Farm Test",
    "ConcurrentTasks": 1,
    "Department": "",
    "ForceReloadPlugin": true,
    "FrameDependencyOffsetEnd": 0,
    "FrameDependencyOffsetStart": 0,
    "Frames": "1001-1059x16,1001-1059x8,1001-1059x4,1001-1059x2,1001-1059x1",
    "Group": null,
    "InitialStatus": "Active",
    "IsFrameDependent": false,
    "JobDependencies": "",
    "JobDependencyPercentage": -1,
    "LimitConcurrentTasksToNumberOfCpus": true,
    "MachineName": "lenovo",
    "Name": "Test Production - SH030 - 0_1001-1059_0 - Rendering - MoN_shot_rendering_v044_4-4-3.blend - 148 - blender",
    "OnJobComplete": "Nothing",
    "Plugin": "CommandLine",
    "Pool": null,
    "Priority": 70,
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
    "UserName": "michael"
  },
  "PluginInfo": {
    "Arguments": "--enable-autoexec --background '/data/share/projects/ayon/MovieNight/shot/work/rendering/MoN_shot_rendering_v044_4-4-3.blend' --render-output '/data/share/AWSPortalRoot1/out/Test Production/Shot/SH030/Rendering/148/raw/MoN_shot_rendering_v044_4-4-3.####.exr' --render-format EXR --engine CYCLES --frame-start <STARTFRAME> --frame-end <ENDFRAME> --threads 0 --render-anim -- --cycles-print-stats",
    "Executable": "/data/share/rez-packages/packages/blender/4.4.3/blender"
  }
}
```

## Headers

```json
{
  "Accept-Charset": "UTF-8",
  "Content-Type": "application/json"
}
```

## Raw Request

```json
{
  "auth": null,
  "cookies": null,
  "data": "{\n  \"AuxFiles\": [],\n  \"IdOnly\": false,\n  \"JobInfo\": {\n    \"BatchName\": \"Batch: Test Production - SH030 - 0_1001-1059_0 - Rendering - MoN_shot_rendering_v044_4-4-3.blend - 148 - blender\",\n    \"ChunkSize\": 1,\n    \"Comment\": \"Movie Night Farm Test\",\n    \"ConcurrentTasks\": 1,\n    \"Department\": \"\",\n    \"ForceReloadPlugin\": true,\n    \"FrameDependencyOffsetEnd\": 0,\n    \"FrameDependencyOffsetStart\": 0,\n    \"Frames\": \"1001-1059x16,1001-1059x8,1001-1059x4,1001-1059x2,1001-1059x1\",\n    \"Group\": null,\n    \"InitialStatus\": \"Active\",\n    \"IsFrameDependent\": false,\n    \"JobDependencies\": \"\",\n    \"JobDependencyPercentage\": -1,\n    \"LimitConcurrentTasksToNumberOfCpus\": true,\n    \"MachineName\": \"lenovo\",\n    \"Name\": \"Test Production - SH030 - 0_1001-1059_0 - Rendering - MoN_shot_rendering_v044_4-4-3.blend - 148 - blender\",\n    \"OnJobComplete\": \"Nothing\",\n    \"Plugin\": \"CommandLine\",\n    \"Pool\": null,\n    \"Priority\": 70,\n    \"Protected\": false,\n    \"RequiredAssets\": \"\",\n    \"ResumeOnCompleteDependencies\": true,\n    \"ResumeOnDeletedDependencies\": false,\n    \"ResumeOnFailedDependencies\": false,\n    \"ScriptDependencies\": \"\",\n    \"SecondaryPool\": null,\n    \"Sequential\": false,\n    \"SuppressEvents\": false,\n    \"SynchronizeAllAuxiliaryFiles\": false,\n    \"UserName\": \"michael\"\n  },\n  \"PluginInfo\": {\n    \"Arguments\": \"--enable-autoexec --background '/data/share/projects/ayon/MovieNight/shot/work/rendering/MoN_shot_rendering_v044_4-4-3.blend' --render-output '/data/share/AWSPortalRoot1/out/Test Production/Shot/SH030/Rendering/148/raw/MoN_shot_rendering_v044_4-4-3.####.exr' --render-format EXR --engine CYCLES --frame-start <STARTFRAME> --frame-end <ENDFRAME> --threads 0 --render-anim -- --cycles-print-stats\",\n    \"Executable\": \"/data/share/rez-packages/packages/blender/4.4.3/blender\"\n  }\n}",
  "files": [],
  "headers": {
    "Accept-Charset": "UTF-8",
    "Content-Type": "application/json"
  },
  "hooks": {
    "response": []
  },
  "json": null,
  "method": "POST",
  "params": {},
  "url": "http://miniboss.meemoo.lan:8899/api/jobs"
}
```

## Response

```json
{
  "Aux": [],
  "Bad": [],
  "ComFra": 0,
  "CompletedChunks": 0,
  "ConcurrencyToken": null,
  "DataSize": -1,
  "Date": "2026-11-28T15:24:28.345+00:00",
  "DateComp": "0001-01-01T00:00:00Z",
  "DateStart": "0001-01-01T00:00:00Z",
  "Errs": 0,
  "ExtraElements": null,
  "FailedChunks": 0,
  "IsSub": false,
  "Mach": "lenovo",
  "Main": false,
  "MainEnd": 0,
  "MainStart": 0,
  "OutDir": [],
  "OutFile": [],
  "PendingChunks": 0,
  "Plug": "CommandLine",
  "Props": {
    "AWSPortalAssetFileWhitelist": [],
    "AWSPortalAssets": [],
    "AutoTime": false,
    "AuxSync": false,
    "Batch": "Batch: Test Production - SH030 - 0_1001-1059_0 - Rendering - MoN_shot_rendering_v044_4-4-3.blend - 148 - blender",
    "Chunk": 1,
    "Cmmt": "Movie Night Farm Test",
    "Conc": 1,
    "ConcLimt": true,
    "Dep": [],
    "DepComp": true,
    "DepDel": false,
    "DepFail": false,
    "DepFrame": false,
    "DepFrameEnd": 0,
    "DepFrameStart": 0,
    "DepPer": -1.0,
    "Dept": "",
    "Env": {},
    "EnvOnly": false,
    "EventDir": "",
    "EventOI": [],
    "Ex0": "",
    "Ex1": "",
    "Ex2": "",
    "Ex3": "",
    "Ex4": "",
    "Ex5": "",
    "Ex6": "",
    "Ex7": "",
    "Ex8": "",
    "Ex9": "",
    "ExDic": {},
    "FrameTimeout": false,
    "Frames": "1001,1017,1033,1049,1009,1025,1041,1057,1005,1013,1021,1029,1037,1045,1053,1003,1007,1011,1015,1019,1023,1027,1031,1035,1039,1043,1047,1051,1055,1059,1002,1004,1006,1008,1010,1012,1014,1016,1018,1020,1022,1024,1026,1028,1030,1032,1034,1036,1038,1040,1042,1044,1046,1048,1050,1052,1054,1056,1058",
    "FriStart": "-10675199.02:48:05.4775808",
    "FriStop": "-10675199.02:48:05.4775808",
    "Grp": "none",
    "InitializePluginTime": 0,
    "Int": false,
    "IntPer": 100,
    "JobFailErr": 0,
    "JobFailOvr": false,
    "Limits": [],
    "ListedSlaves": [],
    "MachLmt": 0,
    "MachLmtProg": -1.0,
    "MaxTime": 0,
    "MinTime": 0,
    "MonStart": "-10675199.02:48:05.4775808",
    "MonStop": "-10675199.02:48:05.4775808",
    "Name": "Test Production - SH030 - 0_1001-1059_0 - Rendering - MoN_shot_rendering_v044_4-4-3.blend - 148 - blender",
    "NoBad": false,
    "NoEvnt": false,
    "NotEmail": [],
    "NotNote": "",
    "NotOvr": false,
    "NotUser": [
      "michael"
    ],
    "OnComp": 2,
    "OptIns": {},
    "OverAutoClean": false,
    "OverClean": false,
    "OverCleanDays": 0,
    "OverCleanType": 1,
    "OvrTaskEINames": false,
    "PathMap": [],
    "PlugDir": "",
    "PlugInfo": {
      "Arguments": "--enable-autoexec --background '/data/share/projects/ayon/MovieNight/shot/work/rendering/MoN_shot_rendering_v044_4-4-3.blend' --render-output '/data/share/AWSPortalRoot1/out/Test Production/Shot/SH030/Rendering/148/raw/MoN_shot_rendering_v044_4-4-3.####.exr' --render-format EXR --engine CYCLES --frame-start <STARTFRAME> --frame-end <ENDFRAME> --threads 0 --render-anim -- --cycles-print-stats",
      "Executable": "/data/share/rez-packages/packages/blender/4.4.3/blender"
    },
    "PoJobScrp": "",
    "PoTskScrp": "",
    "Pool": "none",
    "PrJobScrp": "",
    "PrTskScrp": "",
    "Pri": 70,
    "Protect": false,
    "Region": "",
    "Reload": true,
    "RemTmT": 0,
    "ReqAss": [],
    "SatStart": "-10675199.02:48:05.4775808",
    "SatStop": "-10675199.02:48:05.4775808",
    "Schd": 0,
    "SchdDate": "2026-11-28T15:24:28.3445303+00:00",
    "SchdDays": 1,
    "SchdStop": "0001-01-01T00:00:00Z",
    "ScrDep": [],
    "SecPool": "",
    "Seq": false,
    "SndEmail": false,
    "SndPopup": false,
    "SndWarn": true,
    "StartTime": 0,
    "SunStart": "-10675199.02:48:05.4775808",
    "SunStop": "-10675199.02:48:05.4775808",
    "TaskEx0": "",
    "TaskEx1": "",
    "TaskEx2": "",
    "TaskEx3": "",
    "TaskEx4": "",
    "TaskEx5": "",
    "TaskEx6": "",
    "TaskEx7": "",
    "TaskEx8": "",
    "TaskEx9": "",
    "Tasks": 59,
    "ThuStart": "-10675199.02:48:05.4775808",
    "ThuStop": "-10675199.02:48:05.4775808",
    "TimeScrpt": false,
    "Timeout": 1,
    "TskFailErr": 0,
    "TskFailOvr": false,
    "TueStart": "-10675199.02:48:05.4775808",
    "TueStop": "-10675199.02:48:05.4775808",
    "User": "michael",
    "WedStart": "-10675199.02:48:05.4775808",
    "WedStop": "-10675199.02:48:05.4775808",
    "White": false
  },
  "Purged": false,
  "QueuedChunks": 0,
  "RenderingChunks": 0,
  "SnglTskPrg": "0 %",
  "Stat": 1,
  "SuspendedChunks": 0,
  "Tile": false,
  "TileCount": 0,
  "TileFile": [],
  "TileFrame": 0,
  "TileX": 0,
  "TileY": 0,
  "_id": "6b0af22c1953545025e28541"
}
```

## Curl

```shell
curl \
    -X POST \
    http://miniboss.meemoo.lan:8899/api/jobs \
    -H "Content-Type: application/json" \
    -H "Accept-Charset: UTF-8" \
    -d @job_info.json
```

```
PYTHONPATH="${PYTHONPATH:+:PYTHONPATH}/data/share/tools/AYON-deps/addons/core_1.9.12/ayon_core/vendor/python:/data/share/tools/AYON-deps/addons/aftereffects_0.3.7:/data/share/tools/AYON-deps/addons/applications_1.4.6:/data/share/tools/AYON-deps/addons/ayon_ocio_1.2.2:/data/share/tools/AYON-deps/addons/ayon_third_party_1.4.0:/data/share/tools/AYON-deps/addons/blender_1.1.9:/data/share/tools/AYON-deps/addons/celaction_0.2.5:/data/share/tools/AYON-deps/addons/cinema4d_0.2.0:/data/share/tools/AYON-deps/addons/clockify_0.2.2:/data/share/tools/AYON-deps/addons/core_1.9.12:/data/share/tools/AYON-deps/addons/deadline_0.7.3:/data/share/tools/AYON-deps/addons/equalizer_0.2.1:/data/share/tools/AYON-deps/addons/flame_1.4.3:/data/share/tools/AYON-deps/addons/fusion_0.4.2:/data/share/tools/AYON-deps/addons/harmony_0.5.4:/data/share/tools/AYON-deps/addons/hiero_0.6.3:/data/share/tools/AYON-deps/addons/houdini_0.10.7:/data/share/tools/AYON-deps/addons/kitsu_1.2.7:/data/share/tools/AYON-deps/addons/marvelous_designer_1.1.3:/data/share/tools/AYON-deps/addons/max_0.5.1:/data/share/tools/AYON-deps/addons/maya_0.6.12:/data/share/tools/AYON-deps/addons/mocha_1.1.0:/data/share/tools/AYON-deps/addons/motionbuilder_0.2.1:/data/share/tools/AYON-deps/addons/nuke_0.4.15:/data/share/tools/AYON-deps/addons/openrv_1.2.3:/data/share/tools/AYON-deps/addons/photoshop_0.4.7:/data/share/tools/AYON-deps/addons/premiere_0.2.3:/data/share/tools/AYON-deps/addons/resolve_0.6.3:/data/share/tools/AYON-deps/addons/silhouette_0.2.2:/data/share/tools/AYON-deps/addons/sitesync_1.3.2:/data/share/tools/AYON-deps/addons/slack_1.3.1:/data/share/tools/AYON-deps/addons/substancedesigner_0.2.1:/data/share/tools/AYON-deps/addons/substancepainter_0.3.6:/data/share/tools/AYON-deps/addons/timers_manager_0.2.0:/data/share/tools/AYON-deps/addons/traypublisher_0.4.5:/data/share/tools/AYON-deps/addons/tvpaint_0.4.3:/data/share/tools/AYON-deps/addons/unreal_0.4.0:/data/share/tools/AYON-deps/addons/zbrush_0.4.1:/data/share/tools/AYON-deps/dependency_packages/ayon_2609041250_linux-rocky9.zip/dependencies"
PYTHONPATH="/data/share/tools/AYON-deps/addons/core_1.9.12/ayon_core${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONPATH

set -x

blender \
    --background \
    "${MOVIE_NIGHT_BLEND_FILE}" \
    --python "${PY_TMP}"

set +x
```

We currently use the [`CommandLine`](https://docs.thinkboxsoftware.com/products/deadline/latest/1_User%20Manual/manual/app-command-line.html) plugin 
- Investigate [`CommandScript`](https://docs.thinkboxsoftware.com/products/deadline/latest/1_User%20Manual/manual/app-command-script.html) plugin
- Investigate [`Python`](https://docs.thinkboxsoftware.com/products/deadline/latest/1_User%20Manual/manual/app-python.html) plugin

Environment Variables:
- [Job Environment Variables](https://docs.thinkboxsoftware.com/products/deadline/latest/1_User%20Manual/manual/environment.html#job-environment-variables)

worker log:
```
2026-11-30 12:29:28:  0: STDOUT: warning: auto-disabling sandboxing because the prerequisite namespaces are not available and 'sandbox-fallback' is enabled; use '--no-sandbox' or specify 'sandbox = false' setting to silence this warning
```

Tests:
```shell
nix run github:michimussato/flake-prod#blender-4-4-3-app -- --background --help
nix develop github:michimussato/flake-prod#blender-4-4-3-devshell
nix --experimental-features "nix-command flakes" run github:michimussato/flake-prod#blender-4-4-3-app -- --background "/data/share/projects/ayon/MovieNight/shot/publish/workfile/workfileRendering/hero/MoN_shot_workfileRendering_hero.blend" --python /data/share/projects/ayon/MovieNight/tmp.3h1RmVXC0Z.py --render-format EXR --engine CYCLES --frame-start 1001 --frame-end 1001 --threads 0 --render-anim -- --cycles-print-stats
```

```shell
export MOVIE_NIGHT_BLEND_FILE="/data/share/projects/ayon/MovieNight/shot/publish/workfile/workfileRendering/hero/MoN_shot_workfileRendering_hero.blend"
export FRAMES="1001-1059"
export AYON_SCREENSHOT="/data/share/projects/ayon/MovieNight/shot/publish/texture/textureBadSantaScreenshot/hero/MoN_shot_textureBadSantaScreenshot_hero.jpg"
export AYON_DATE="/data/share/projects/ayon/MovieNight/shot/publish/texture/textureBadSantaDate/hero/MoN_shot_textureBadSantaDate_hero.png"
export AYON_BARCODE="/data/share/projects/ayon/MovieNight/shot/publish/texture/textureBadSantaBarcode/hero/MoN_shot_textureBadSantaBarcode_hero.png"
export AYON_POSTER="/data/share/projects/ayon/MovieNight/shot/publish/texture/textureBadSantaPoster/hero/MoN_shot_textureBadSantaPoster_hero.jpg"
export MOVIE_NIGHT_PROJECT="BadSanta"
export RENDER_ROOT="/data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_2"

export PYTHONPATH="/data/share/tools/AYON-deps/addons/core_1.9.12/ayon_core:/data/share/tools/AYON-deps/addons/core_1.9.12/ayon_core/vendor/python:/data/share/tools/AYON-deps/addons/aftereffects_0.3.7:/data/share/tools/AYON-deps/addons/applications_1.4.6:/data/share/tools/AYON-deps/addons/ayon_ocio_1.2.2:/data/share/tools/AYON-deps/addons/ayon_third_party_1.4.0:/data/share/tools/AYON-deps/addons/blender_1.1.9:/data/share/tools/AYON-deps/addons/celaction_0.2.5:/data/share/tools/AYON-deps/addons/cinema4d_0.2.0:/data/share/tools/AYON-deps/addons/clockify_0.2.2:/data/share/tools/AYON-deps/addons/core_1.9.12:/data/share/tools/AYON-deps/addons/deadline_0.7.3:/data/share/tools/AYON-deps/addons/equalizer_0.2.1:/data/share/tools/AYON-deps/addons/flame_1.4.3:/data/share/tools/AYON-deps/addons/fusion_0.4.2:/data/share/tools/AYON-deps/addons/harmony_0.5.4:/data/share/tools/AYON-deps/addons/hiero_0.6.3:/data/share/tools/AYON-deps/addons/houdini_0.10.7:/data/share/tools/AYON-deps/addons/kitsu_1.2.7:/data/share/tools/AYON-deps/addons/marvelous_designer_1.1.3:/data/share/tools/AYON-deps/addons/max_0.5.1:/data/share/tools/AYON-deps/addons/maya_0.6.12:/data/share/tools/AYON-deps/addons/mocha_1.1.0:/data/share/tools/AYON-deps/addons/motionbuilder_0.2.1:/data/share/tools/AYON-deps/addons/nuke_0.4.15:/data/share/tools/AYON-deps/addons/openrv_1.2.3:/data/share/tools/AYON-deps/addons/photoshop_0.4.7:/data/share/tools/AYON-deps/addons/premiere_0.2.3:/data/share/tools/AYON-deps/addons/resolve_0.6.3:/data/share/tools/AYON-deps/addons/silhouette_0.2.2:/data/share/tools/AYON-deps/addons/sitesync_1.3.2:/data/share/tools/AYON-deps/addons/slack_1.3.1:/data/share/tools/AYON-deps/addons/substancedesigner_0.2.1:/data/share/tools/AYON-deps/addons/substancepainter_0.3.6:/data/share/tools/AYON-deps/addons/timers_manager_0.2.0:/data/share/tools/AYON-deps/addons/traypublisher_0.4.5:/data/share/tools/AYON-deps/addons/tvpaint_0.4.3:/data/share/tools/AYON-deps/addons/unreal_0.4.0:/data/share/tools/AYON-deps/addons/zbrush_0.4.1:/data/share/tools/AYON-deps/dependency_packages/ayon_2609041250_linux-rocky9.zip/dependencies"

# https://wiki.nixos.org/wiki/OpenGL#cite_note-1
# hardware.graphics.enable = true;
nix run github:michimussato/flake-prod#blender-4-4-3-app -- --background "/data/share/projects/ayon/MovieNight/shot/publish/workfile/workfileRendering/hero/MoN_shot_workfileRendering_hero.blend" --python /data/share/projects/ayon/MovieNight/tmp.3h1RmVXC0Z.py

nix develop github:michimussato/flake-prod#blender-4-4-3-devshell --command fhs
```

Execute in shell:
- no executable (just choose shell)
- and set arguments
```
2026-12-01 00:13:15:  0: INFO: Arguments: /usr/bin/env
2026-12-01 00:13:15:  0: INFO: Execute in Shell: True
2026-12-01 00:13:15:  0: INFO: Running as user: root
2026-12-01 00:13:15:  0: INFO: Executable: "/bin/bash"
2026-12-01 00:13:15:  0: INFO: Argument: -c "/usr/bin/env"
2026-12-01 00:13:15:  0: INFO: Full Command: "/bin/bash" -c "/usr/bin/env"
```

```
2026-12-01 00:56:53:  0: STDOUT: EGL Error (0x300C): EGL_BAD_PARAMETER: One or more argument values are invalid.
2026-12-01 00:56:53:  0: STDOUT: EGL Error (0x300C): EGL_BAD_PARAMETER: One or more argument values are invalid.
2026-12-01 00:56:53:  0: STDOUT: EGL Error (0x300C): EGL_BAD_PARAMETER: One or more argument values are invalid.
2026-12-01 00:56:53:  0: STDOUT: EGL Error (0x300C): EGL_BAD_PARAMETER: One or more argument values are invalid.
2026-12-01 00:56:53:  0: STDOUT: blender: ../external_epoxy/src/dispatch_common.c:872: epoxy_get_proc_address: Assertion `0 && "Couldn't find current GLX or EGL context.\n"' failed.
2026-12-01 00:56:57:  0: INFO: Process returned: 134
```
- Do we need a shell?
  - does not look like
``
```
-> it looks like we're running out of disk space!
- `-rw-------   1 root root 4294967296 Jan 16  2026 swap.img`


Working example
```shell
/data/share/rez-packages/packages/blender/4.4.3/blender \
--enable-autoexec --background '/data/share/projects/ayon/MovieNight/shot/work/rendering/MoN_shot_rendering_v044_4-4-3.blend' --render-output '/data/share/AWSPortalRoot1/out/Test Production/Shot/SH030/Rendering/148/raw/MoN_shot_rendering_v044_4-4-3.####.exr' --render-format EXR --engine CYCLES --frame-start 1001 --frame-end 1001 --threads 0 --render-anim -- --cycles-print-stats
```
Working example
```shell
/data/share/rez-packages/packages/blender/4.4.3/blender \
--enable-autoexec --background '/data/share/projects/ayon/MovieNight/shot/publish/workfile/workfileRendering/hero/MoN_shot_workfileRendering_hero.blend' --render-output '/data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_3/####.exr' --engine CYCLES --frame-start 1001 --frame-end 1001 --threads 0 --render-anim -- --cycles-print-stats
```

Testing in Docker

```shell
# nixos/nix:latest does not have an /etc/os-release file that 
# nix --experimental-features "nix-command flakes" run 'github:numtide/system-manager' -- switch --flake github:michimussato/flake-prod?dir=nix-system-graphics
# expects to be present
docker run --privileged -it --rm --volume "/data:/data" nixos/nix:latest
# unset DISPLAY
# nix-shell -p wlroots
# nix-shell -p libsm libxext ffmpeg libglvnd libGLU
nix --experimental-features "nix-command flakes" run github:michimussato/flake-prod#blender-4-4-3-app -- --background "/data/share/projects/ayon/MovieNight/shot/publish/workfile/workfileRendering/hero/MoN_shot_workfileRendering_hero.blend" --python /data/share/projects/ayon/MovieNight/tmp.3h1RmVXC0Z.py --render-format EXR --engine CYCLES --frame-start 1001 --frame-end 1001 --threads 0 --render-anim -- --cycles-print-stats
```

```shell
#docker run --gpus all -e DISPLAY -v "/tmp/.X11-unix:/tmp/.X11-unix" --privileged -it --rm --volume "/data:/data" docker.io/debian:bullseye-slim
# /run/dbus/system_bus_socket
# - https://docs.balena.io/learn/develop/runtime#dbus-communication-with-host-os
# - https://github.com/balena-io/docs/pull/1395/changes#diff-376f4550ec3fb06b6aa4c747241f13780e126078eb30e773891bda9aa49574c0
# - https://askubuntu.com/questions/1038160/no-run-dbus-system-bus-socket

# CAPS
# bwrap: Creating new namespace failed: Operation not permitted
# -> CAP_SYS_ADMIN
# bwrap: pivot_root: Operation not permitted
# -> ?

# Two approaches
# 1. mount 
#    --volume "/run/opengl-driver:/run/opengl-driver"
#    --volume "/run/opengl-driver-32:/run/opengl-driver-32"
#    from the host directly
#    - [x] tested
#      - [x] functional
#      - [ ] not functional
# 2. install OpenGL drivers (mesa or mesa-utils) inside the
#    container
#    - [x] tested
#      - [ ] functional
#      - [x] not functional
#
# Only 1.) seems to be working. This means that the 
# OpenGL drivers need to be installed on the host directly
# where the containers will be running.
file /run/opengl-driver > /dev/null || echo "/run/opengl-driver not found. Install mesa/mesa-utils."
file /run/opengl-driver-32 > /dev/null || echo "/run/opengl-driver-32 not found. Install mesa/mesa-utils."
docker run \
    -it \
    --rm \
    --privileged \
    --volume "/run/opengl-driver:/run/opengl-driver" \
    --volume "/run/opengl-driver-32:/run/opengl-driver-32" \
    --volume "/data:/data" \
    docker.io/debian:bullseye-slim
    # docker.io/debian:trixie

echo 'deb http://archive.debian.org/debian bullseye main' >> /etc/apt/sources.list
echo 'deb http://archive.debian.org/debian-security bullseye-security main' >> /etc/apt/sources.list
echo 'deb http://archive.debian.org/debian bullseye-updates main' >> /etc/apt/sources.list

apt -y update \
    && apt -y install \
        curl \
        xz-utils

# curl --proto '=https' --tlsv1.2 -L https://nixos.org/nix/install | sh -s -- --no-daemon \
# -> warning: installing Nix as root is not supported by this script!
curl --proto '=https' --tlsv1.2 -L https://nixos.org/nix/install | sh -s -- --daemon \
    && exec $SHELL

# Verify nix installation:
nix-shell -p nix-info --run "nix-info -m"
# ---- Reminders -----------------------------------------------------------------
# [ 1 ]
# Nix won't work in active shell sessions until you restart them.
# 
# [ 2 ]
# I don't support your init system yet; you may want to add nix-daemon manually.
# -> exec $SHELL


# only "experimental-features = nix-command flakes" seems to have an effect here
# but anyhow...
# - https://cache.numtide.com/index.html
# - https://nix.dev/manual/nix/2.18/command-ref/conf-file#command-line-flags
#mkdir -p /etc/nix
echo "experimental-features = nix-command flakes" >> /etc/nix/nix.conf
# echo "extra-substituters = https://cache.numtide.com" >> /etc/nix/nix.conf
# echo "extra-trusted-public-keys = niks3.numtide.com-1:DTx8wZduET09hRmMtKdQDxNNthLQETkc/yaX7M4qK0g=" >> /etc/nix/nix.conf



# nix run 'github:numtide/system-manager' -- switch --flake github:michimussato/flake-prod?dir=nix-system-graphics --sudo
# [...]
# # All pre-activation assertions succeeded.
# [2026-12-02T08:35:21Z INFO  system_manager_engine::activate] Activating etc files...
# [2026-12-02T08:35:21Z INFO  system_manager_engine::activate::etc_files] Reading etc file definitions...
# [2026-12-02T08:35:21Z INFO  system_manager_engine::activate::etc_files] Creating /etc entries in /etc[2026-12-02T08:35:21Z INFO  system_manager_engine::activate] Restarting sysinit-reactivation.target...[2026-12-02T08:35:21Z ERROR system_manager_engine] Failed to connect to socket /run/dbus/system_bus_socket: No such file or directory
# [2026-12-02T08:35:21Z ERROR system_manager] Engine command exited with status 1

# thread 'main' (9200) panicked at crates/system-manager-engine/src/activate/tmp_files.rs:32:10:
# Error forking process: Os { code: 2, kind: NotFound, message: "No such file or directory" }
# note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
# [2026-12-02T09:03:05Z ERROR system_manager] Engine command exited with status unknown
#
# -e "DBUS_SYSTEM_BUS_ADDRESS=unix:path=/host/run/dbus/system_bus_socket" -> -e "DBUS_SYSTEM_BUS_ADDRESS=unix:path=/run/dbus/system_bus_socket"
# --volume "/run/dbus/system_bus_socket:/host/run/dbus/system_bus_socket" -> --volume "/run/dbus/system_bus_socket:/run/dbus/system_bus_socket"
# => No effect

#nix --experimental-features "nix-command flakes" develop github:michimussato/flake-prod#blender-4-4-3-devshell --command fhs 
```

Render tests:
- [x] ~~[FAIL] `nix run github:michimussato/flake-prod#blender-4-4-3-app -- --background "/data/share/projects/ayon/MovieNight/shot/publish/workfile/workfileRendering/hero/MoN_shot_workfileRendering_hero.blend" --python /data/share/projects/ayon/MovieNight/tmp.py`~~
- [x] ~~[FAIL] `xvfb-run nix run github:michimussato/flake-prod#blender-4-4-3-app -- --background "/data/share/projects/ayon/MovieNight/shot/publish/workfile/workfileRendering/hero/MoN_shot_workfileRendering_hero.blend" --python /data/share/projects/ayon/MovieNight/tmp.py`~~
- [x] ~~[SUCCESS] `nix run github:michimussato/flake-prod#blender-4-4-3-app-xvfb -- --background "/data/share/projects/ayon/MovieNight/shot/publish/workfile/workfileRendering/hero/MoN_shot_workfileRendering_hero.blend" --python /data/share/projects/ayon/MovieNight/tmp.py`~~
- [x] [SUCCESS] `nix run github:michimussato/flake-prod#blender-4-4-3-app-xvfb -- --background "/data/share/projects/ayon/MovieNight/shot/publish/workfile/workfileRendering/hero/MoN_shot_workfileRendering_hero.blend" --python /data/share/projects/ayon/MovieNight/env.tmp.py`
- [ ] [RESULT] `nix run --impure github:michimussato/flake-prod#blender-4-4-3-app-xvfb -- --background "/data/share/projects/ayon/MovieNight/shot/publish/workfile/workfileRendering/hero/MoN_shot_workfileRendering_hero.blend" --python /data/share/projects/ayon/MovieNight/tmp.3h1RmVXC0Z.py`

```shell
docker pull ccr.ccs.tencentyun.com/huanngzh/bpyrenderer:v1.0.0
```


Ubuntu 24 VM

```shell
sudo apt -y install curl
curl --proto '=https' --tlsv1.2 -L https://nixos.org/nix/install | sh -s -- --daemon \
    && exec $SHELL

# Needed in /etc/nix/nix.conf?
# experimental-features = nix-command flakes
# build-users-group = nixbld
# 
# -> trusted-users = @users

nix run 'github:numtide/system-manager' -- switch --flake github:michimussato/flake-prod?dir=nix-system-graphics --sudo

nix shell 'nixpkgs#mesa-demos' --command glxgears
```

Ubuntu Server

```shell
# without nix-system-graphics
nix shell 'nixpkgs#mesa-demos' 'nixpkgs#xvfb-run' --command xvfb-run glxgears
# errors with rgb

# which nix-system-graphis
# prints fps stats
```