import pathlib
from typing import Dict, List

from OpenStudioLandscapes.engine.config.models import FeatureBaseModel
from pydantic import (
    Field,
    PositiveInt,
)

from OpenStudioLandscapes.Deadline_10_2.constants import (
    ASSET_HEADER,
    LOGGER,
    dist,
)


class Config(FeatureBaseModel):
    feature_name: str = dist.name

    group_name: str = ASSET_HEADER["group_name"]

    key_prefixes: List[str] = ASSET_HEADER["key_prefix"]

    enabled: bool = Field(
        default=False,
        description="Not enabled by default because this Feature "
        "has some basic requirements, such as the installers.",
    )

    deadline_10_2_installer_aws_portal_link: pathlib.Path = Field(
        default="<NOT_SET__CHANGE_ME>",
        description="The full path to the downloaded `AWSPortalLink-1.2.x.x-linux-x64-installer.run` "
        "file. The installer itself is not part of this Feature. For more information, "
        "see https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2?tab=readme-ov-file#get-deadline",
    )

    deadline_10_2_installer_deadline_client: pathlib.Path = Field(
        default="<NOT_SET__CHANGE_ME>",
        description="The full path to the downloaded `DeadlineClient-10.2.x.x-linux-x64-installer.run` "
        "file. The installer itself is not part of this Feature. For more information, "
        "see https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2?tab=readme-ov-file#get-deadline",
    )

    deadline_10_2_installer_deadline_repository: pathlib.Path = Field(
        default="<NOT_SET__CHANGE_ME>",
        description="The full path to the downloaded `DeadlineRepository-10.2.x.x-linux-x64-installer.run` "
        "file. The installer itself is not part of this Feature. For more information, "
        "see https://github.com/michimussato/OpenStudioLandscapes-Deadline-10-2?tab=readme-ov-file#get-deadline",
    )

    deadline_10_2_repository_install_destination: pathlib.Path = Field(
        default=pathlib.Path(
            "{DOT_LANDSCAPES}/{LANDSCAPE}/{FEATURE}/data/opt/Thinkbox/DeadlineRepository10"
        ),
        description="For an OverlayFS, this is the lowest (read-only) lowerdir.",
    )

    deadline_10_2_repository_work_dir: pathlib.Path = Field(
        default=pathlib.Path(
            "{DOT_LANDSCAPES}/{LANDSCAPE}/{FEATURE}/data/opt/Thinkbox/DeadlineRepository10"
        ),
        description="If not using OverlayFS, this is usually the same value "
        "as deadline_10_2_repository_install_destination. If "
        "the repository resides on an OverlayFS, this is the "
        "resulting mount point of the overlay.",
    )

    deadline_10_2_database_install_destination: pathlib.Path = Field(
        default=pathlib.Path(
            "{DOT_LANDSCAPES}/{LANDSCAPE}/{FEATURE}/data/opt/Thinkbox/DeadlineDatabase10"
        ),
    )

    deadline_10_2_RCS_HTTP_PORT_HOST: PositiveInt = Field(
        default=8888,
        # description="The Kitsu container port.",
        frozen=True,
    )

    deadline_10_2_RCS_HTTP_PORT_CONTAINER: PositiveInt = Field(
        default=8888,
        # description="The Kitsu container port.",
        frozen=True,
    )

    deadline_10_2_WEBSERVICE_HTTP_PORT_HOST: PositiveInt = Field(
        default=8899,
        # description="The Kitsu container port.",
        frozen=True,
    )

    deadline_10_2_WEBSERVICE_HTTP_PORT_CONTAINER: PositiveInt = Field(
        default=8899,
        # description="The Kitsu container port.",
        frozen=True,
    )

    deadline_10_2_LAUNCHER_LISTENING_PORT: PositiveInt = Field(
        default=17000,
        # description="The Kitsu container port.",
        frozen=True,
    )

    deadline_10_2_AUTO_CONFIGURATION_PORT: PositiveInt = Field(
        default=17001,
        # description="The Kitsu container port.",
        frozen=True,
    )

    deadline_10_2_SLAVE_STARTUP_PORT: PositiveInt = Field(
        default=17003,
        # description="The Kitsu container port.",
        frozen=True,
    )

    deadline_10_2_LICENSE_FORWARDER_LISTENING_PORT: PositiveInt = Field(
        # Todo:
        #  - [ ] Check if this port setting is correct (clash with
        #        deadline_10_2_SLAVE_STARTUP_PORT?
        default=17003,
        # description="The Kitsu container port.",
        frozen=True,
    )

    deadline_10_2_APPLICATION_STARTUP_PORT: PositiveInt = Field(
        default=17006,
        frozen=True,
    )

    deadline_10_2_DISABLE_LOCAL_PULSE: bool = Field(
        default=False,
    )

    deadline_10_2_DISABLE_LOCAL_WORKER: bool = Field(
        default=True,
    )

    # MongoDB

    deadline_10_2_mongodb_docker_image: str = Field(
        default="docker.io/mongodb/mongodb-community-server:4.4-ubuntu2004@sha256:875cf0d3406bc6b6c8a41865b1b6659e3a731fdafb596c5defc282b59a585595",
        # https://hub.docker.com/layers/mongodb/mongodb-community-server/4.4-ubuntu2004/images/sha256-875cf0d3406bc6b6c8a41865b1b6659e3a731fdafb596c5defc282b59a585595
        frozen=True,
        # mongodb@mongodb-10-2:/$ mongo --version
        # MongoDB shell version v4.4.29
        # Build Info: {
        #     "version": "4.4.29",
        #     "gitVersion": "f4dda329a99811c707eb06d05ad023599f9be263",
        #     "openSSLVersion": "OpenSSL 1.1.1f  31 Mar 2020",
        #     "modules": [],
        #     "allocator": "tcmalloc",
        #     "environment": {
        #         "distmod": "ubuntu2004",
        #         "distarch": "x86_64",
        #         "target_arch": "x86_64"
        #     }
        # }
        #
        # {
        #     "AppArmorProfile": "docker-default",
        #     "Args": [
        #         "/usr/local/bin/docker-entrypoint.py",
        #         "--port",
        #         "21017",
        #         "--dbpath",
        #         "/data/db",
        #         "--bind_ip_all",
        #         "--noauth",
        #         "--storageEngine",
        #         "wiredTiger",
        #         "--tlsMode",
        #         "disabled"
        #     ],
        #     "Config": {
        #         "AttachStderr": true,
        #         "AttachStdin": false,
        #         "AttachStdout": true,
        #         "Cmd": [
        #             "--port",
        #             "21017",
        #             "--dbpath",
        #             "/data/db",
        #             "--bind_ip_all",
        #             "--noauth",
        #             "--storageEngine",
        #             "wiredTiger",
        #             "--tlsMode",
        #             "disabled"
        #         ],
        #         "Domainname": "meemoo.lan",
        #         "Entrypoint": [
        #             "python3",
        #             "/usr/local/bin/docker-entrypoint.py"
        #         ],
        #         "Env": [
        #             "OPENSTUDIOLANDSCAPES__DAGSTER_JOBS_IN=/data/share/in",
        #             "TZ=Europe/UTC",
        #             "DEADLINE_PATH=/opt/Thinkbox/Deadline10/bin",
        #             "PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
        #             "HOME=/data/db"
        #         ],
        #         "ExposedPorts": {
        #             "21017/tcp": {},
        #             "27017/tcp": {}
        #         },
        #         "Hostname": "mongodb-10-2.meemoo.lan",
        #         "Image": "docker.io/mongodb/mongodb-community-server:4.4-ubuntu2004",
        #         "Labels": {
        #             "com.docker.compose.config-hash": "71310bd1e978a7a2454d1bb6383940bc806bc535f2458a25c438f78bbc65af1e",
        #             "com.docker.compose.container-number": "1",
        #             "com.docker.compose.depends_on": "",
        #             "com.docker.compose.image": "sha256:875cf0d3406bc6b6c8a41865b1b6659e3a731fdafb596c5defc282b59a585595",
        #             "com.docker.compose.oneoff": "False",
        #             "com.docker.compose.project": "2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer-default",
        #             "com.docker.compose.project.config_files": "/data/local/.openstudiolandscapes/.landscapes/2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer/ComposeScope_default/docker_compose/docker-compose.yml",
        #             "com.docker.compose.project.working_dir": "/data/local/.openstudiolandscapes/.landscapes/2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer/ComposeScope_default/docker_compose",
        #             "com.docker.compose.service": "mongodb-10-2",
        #             "com.docker.compose.version": "5.0.2",
        #             "description": "Container configured with a standalone instance of MongoDB",
        #             "maintainer": "support@mongodb.com",
        #             "name": "MongoDB Standalone",
        #             "org.opencontainers.image.ref.name": "ubuntu",
        #             "org.opencontainers.image.version": "20.04",
        #             "summary": "MongoDB Standalone Container",
        #             "vendor": "MongoDB",
        #             "version": "4.4.29"
        #         },
        #         "OpenStdin": false,
        #         "StdinOnce": false,
        #         "Tty": false,
        #         "User": "mongodb",
        #         "Volumes": {
        #             "/data/configdb": {},
        #             "/data/db": {}
        #         },
        #         "WorkingDir": ""
        #     },
        #     "Created": "2026-11-25T15:23:20.998488059Z",
        #     "Driver": "overlayfs",
        #     "ExecIDs": [
        #         "7503a3f3e76ed5ad0a3b4bd672aaef3edb9cbe043497c33711a6ed181a87ec75"
        #     ],
        #     "GraphDriver": {
        #         "Data": null,
        #         "Name": "overlayfs"
        #     },
        #     "HostConfig": {
        #         "AutoRemove": false,
        #         "Binds": [
        #             "/data/local/.openstudiolandscapes/.landscapes/.persistent/OpenStudioLandscapes-Deadline-10-2/data/opt/Thinkbox/DeadlineDatabase10:/data/db:rw",
        #             "/data:/data:rw"
        #         ],
        #         "BlkioDeviceReadBps": null,
        #         "BlkioDeviceReadIOps": null,
        #         "BlkioDeviceWriteBps": null,
        #         "BlkioDeviceWriteIOps": null,
        #         "BlkioWeight": 0,
        #         "BlkioWeightDevice": null,
        #         "CapAdd": null,
        #         "CapDrop": null,
        #         "Cgroup": "",
        #         "CgroupParent": "",
        #         "CgroupnsMode": "private",
        #         "ConsoleSize": [
        #             0,
        #             0
        #         ],
        #         "ContainerIDFile": "",
        #         "CpuCount": 0,
        #         "CpuPercent": 0,
        #         "CpuPeriod": 0,
        #         "CpuQuota": 0,
        #         "CpuRealtimePeriod": 0,
        #         "CpuRealtimeRuntime": 0,
        #         "CpuShares": 0,
        #         "CpusetCpus": "",
        #         "CpusetMems": "",
        #         "DeviceCgroupRules": null,
        #         "DeviceRequests": null,
        #         "Devices": null,
        #         "Dns": [],
        #         "DnsOptions": [],
        #         "DnsSearch": [],
        #         "ExtraHosts": [],
        #         "GroupAdd": null,
        #         "IOMaximumBandwidth": 0,
        #         "IOMaximumIOps": 0,
        #         "IpcMode": "private",
        #         "Isolation": "",
        #         "Links": null,
        #         "LogConfig": {
        #             "Config": {},
        #             "Type": "json-file"
        #         },
        #         "MaskedPaths": [
        #             "/proc/acpi",
        #             "/proc/asound",
        #             "/proc/interrupts",
        #             "/proc/kcore",
        #             "/proc/keys",
        #             "/proc/latency_stats",
        #             "/proc/sched_debug",
        #             "/proc/scsi",
        #             "/proc/timer_list",
        #             "/proc/timer_stats",
        #             "/sys/devices/virtual/powercap",
        #             "/sys/firmware",
        #             "/sys/devices/system/cpu/cpu0/thermal_throttle",
        #             "/sys/devices/system/cpu/cpu1/thermal_throttle",
        #             "/sys/devices/system/cpu/cpu2/thermal_throttle",
        #             "/sys/devices/system/cpu/cpu3/thermal_throttle"
        #         ],
        #         "Memory": 0,
        #         "MemoryReservation": 0,
        #         "MemorySwap": 0,
        #         "MemorySwappiness": null,
        #         "NanoCpus": 0,
        #         "NetworkMode": "OpenStudioLandscapes_Deadline_10_2.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer",
        #         "OomKillDisable": null,
        #         "OomScoreAdj": 0,
        #         "PidMode": "",
        #         "PidsLimit": null,
        #         "PortBindings": {
        #             "21017/tcp": [
        #                 {
        #                     "HostIp": "",
        #                     "HostPort": "21017"
        #                 }
        #             ]
        #         },
        #         "Privileged": false,
        #         "PublishAllPorts": false,
        #         "ReadonlyPaths": [
        #             "/proc/bus",
        #             "/proc/fs",
        #             "/proc/irq",
        #             "/proc/sys",
        #             "/proc/sysrq-trigger"
        #         ],
        #         "ReadonlyRootfs": false,
        #         "RestartPolicy": {
        #             "MaximumRetryCount": 0,
        #             "Name": "always"
        #         },
        #         "Runtime": "runc",
        #         "SecurityOpt": null,
        #         "ShmSize": 67108864,
        #         "UTSMode": "",
        #         "Ulimits": null,
        #         "UsernsMode": "",
        #         "VolumeDriver": "",
        #         "VolumesFrom": null
        #     },
        #     "HostnamePath": "/data/local/var_lib_docker/containers/b3d1454233ddd26ffa2477de1477a20e6863bca502bbeaeb76bb17dc31eb59ec/hostname",
        #     "HostsPath": "/data/local/var_lib_docker/containers/b3d1454233ddd26ffa2477de1477a20e6863bca502bbeaeb76bb17dc31eb59ec/hosts",
        #     "Id": "b3d1454233ddd26ffa2477de1477a20e6863bca502bbeaeb76bb17dc31eb59ec",
        #     "Image": "sha256:875cf0d3406bc6b6c8a41865b1b6659e3a731fdafb596c5defc282b59a585595",
        #     "LogPath": "/data/local/var_lib_docker/containers/b3d1454233ddd26ffa2477de1477a20e6863bca502bbeaeb76bb17dc31eb59ec/b3d1454233ddd26ffa2477de1477a20e6863bca502bbeaeb76bb17dc31eb59ec-json.log",
        #     "MountLabel": "",
        #     "Mounts": [
        #         {
        #             "Destination": "/data",
        #             "Mode": "rw",
        #             "Propagation": "rslave",
        #             "RW": true,
        #             "Source": "/data",
        #             "Type": "bind"
        #         },
        #         {
        #             "Destination": "/data/configdb",
        #             "Driver": "local",
        #             "Mode": "",
        #             "Name": "a3d295b6e46434eeadc43a8bb24537716a897c18832977aab5d8ad4fa11fe6e6",
        #             "Propagation": "",
        #             "RW": true,
        #             "Source": "/data/local/var_lib_docker/volumes/a3d295b6e46434eeadc43a8bb24537716a897c18832977aab5d8ad4fa11fe6e6/_data",
        #             "Type": "volume"
        #         },
        #         {
        #             "Destination": "/data/db",
        #             "Mode": "rw",
        #             "Propagation": "rprivate",
        #             "RW": true,
        #             "Source": "/data/local/.openstudiolandscapes/.landscapes/.persistent/OpenStudioLandscapes-Deadline-10-2/data/opt/Thinkbox/DeadlineDatabase10",
        #             "Type": "bind"
        #         }
        #     ],
        #     "Name": "/mongodb-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer",
        #     "NetworkSettings": {
        #         "Networks": {
        #             "OpenStudioLandscapes_Deadline_10_2.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer": {
        #                 "Aliases": [
        #                     "mongodb-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer",
        #                     "mongodb-10-2"
        #                 ],
        #                 "DNSNames": [
        #                     "mongodb-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer",
        #                     "mongodb-10-2",
        #                     "b3d1454233dd",
        #                     "mongodb-10-2.meemoo.lan"
        #                 ],
        #                 "DriverOpts": null,
        #                 "EndpointID": "00987938f57551aac46f99266812ce376580028c8377a9972ae2f485dd332676",
        #                 "Gateway": "172.26.0.1",
        #                 "GlobalIPv6Address": "",
        #                 "GlobalIPv6PrefixLen": 0,
        #                 "GwPriority": 0,
        #                 "IPAMConfig": null,
        #                 "IPAddress": "172.26.0.7",
        #                 "IPPrefixLen": 16,
        #                 "IPv6Gateway": "",
        #                 "Links": null,
        #                 "MacAddress": "5a:36:21:55:f5:2c",
        #                 "NetworkID": "d31d0ae508b0c6a9d300ee64094f6806afab13bebd67afb2cc101346562b5157"
        #             }
        #         },
        #         "Ports": {
        #             "21017/tcp": [
        #                 {
        #                     "HostIp": "0.0.0.0",
        #                     "HostPort": "21017"
        #                 },
        #                 {
        #                     "HostIp": "::",
        #                     "HostPort": "21017"
        #                 }
        #             ],
        #             "27017/tcp": null
        #         },
        #         "SandboxID": "291b20875f3ccede54c5c32811e027578802a13c266a4dc78cd363591d12b090",
        #         "SandboxKey": "/var/run/docker/netns/291b20875f3c"
        #     },
        #     "Path": "python3",
        #     "Platform": "linux",
        #     "ProcessLabel": "",
        #     "ResolvConfPath": "/data/local/var_lib_docker/containers/b3d1454233ddd26ffa2477de1477a20e6863bca502bbeaeb76bb17dc31eb59ec/resolv.conf",
        #     "RestartCount": 0,
        #     "State": {
        #         "Dead": false,
        #         "Error": "",
        #         "ExitCode": 0,
        #         "FinishedAt": "2026-11-25T16:14:59.859136159Z",
        #         "OOMKilled": false,
        #         "Paused": false,
        #         "Pid": 2332,
        #         "Restarting": false,
        #         "Running": true,
        #         "StartedAt": "2026-11-25T16:18:25.521892704Z",
        #         "Status": "running"
        #     }
        # }
    )

    deadline_10_2_MONGODB_INSIDE_CONTAINER: bool = Field(
        default=False,
        frozen=True,
    )

    deadline_10_2_MONGO_DB_HOST: str = Field(
        default="mongodb-10-2",
        frozen=True,
    )

    deadline_10_2_MONGO_DB_NAME: str = Field(
        default="deadline10db",
        frozen=True,
    )

    # Todo
    #  - [ ] is there's really a need to expose this?
    deadline_10_2_DEFAULT_DBPATH_CONTAINER: pathlib.Path = Field(
        default=pathlib.Path("/data/db"),
        frozen=True,
    )

    deadline_10_2_MONGO_EXPRESS_PORT_HOST: PositiveInt = Field(
        default=8181,
        frozen=True,
    )

    deadline_10_2_MONGO_EXPRESS_PORT_CONTAINER: PositiveInt = Field(
        default=8081,
        frozen=True,
    )

    deadline_10_2_MONGO_DB_PORT_HOST: PositiveInt = Field(
        default=21017,
        frozen=True,
    )

    deadline_10_2_MONGO_DB_PORT_CONTAINER: PositiveInt = Field(
        default=21017,
        frozen=True,
    )

    # Mongo Express
    # https://hub.docker.com/_/mongo-express/

    deadline_10_2_ME_CONFIG_BASICAUTH_USERNAME: str = Field(
        default="web",
    )

    deadline_10_2_ME_CONFIG_BASICAUTH_PASSWORD: str = Field(
        default="web",
    )

    deadline_10_2_ME_CONFIG_OPTIONS_EDITORTHEME: str = Field(
        default="darcula",
    )

    deadline_10_2_ME_CONFIG_MONGODB_SERVER: str = Field(
        default="mongodb-10-2",
    )

    # Todo:
    #  - [ ] Verify whether MONGO_DB_PORT_CONTAINER or MONGO_DB_PORT_HOST
    #        is actually correct
    deadline_10_2_ME_CONFIG_MONGODB_URL: str = Field(
        default="mongodb://admin:pass@localhost:21017/db?ssl=false",
        # default="mongodb://admin:pass@localhost:{MONGO_DB_PORT_CONTAINER}/db?ssl=false",
        # default="mongodb://admin:pass@localhost:{MONGO_DB_PORT_HOST}/db?ssl=false",
    )

    deadline_10_2_ME_CONFIG_MONGODB_PORT: PositiveInt = Field(
        default=21017,
        frozen=True,
    )

    apt_packages: List = Field(
        default=[
            "bzip2",
        ],
        frozen=True,
    )

    pip_packages: List = Field(
        default=[
            # Todo:
            #  - [ ] (LOW) OpenStudioLandscapes SSL authentication
            # "git+https://github.com/michimussato/SSLGeneration.git@packaging",
            # https://pypi.org/project/gazu/
            "gazu[cli]",
        ],
        frozen=True,
    )

    # my_test_attr: str = Field(
    #     default="hello world",
    # )

    # EXPANDABLE PATHS
    @property
    def deadline_10_2_installer_aws_portal_link_expanded(self) -> pathlib.Path:
        LOGGER.debug(f"{self.env = }")
        if self.env is None:
            raise KeyError("`env` is `None`.")

        LOGGER.debug(f"Expanding {self.deadline_10_2_installer_aws_portal_link}...")
        ret = pathlib.Path(
            self.deadline_10_2_installer_aws_portal_link.expanduser()  # pylint: disable=E1101
            .as_posix()
            .format(
                **{
                    "FEATURE": self.feature_name,
                    **self.env,
                }
            )
        )
        return ret

    @property
    def deadline_10_2_installer_deadline_client_expanded(self) -> pathlib.Path:
        LOGGER.debug(f"{self.env = }")
        if self.env is None:
            raise KeyError("`env` is `None`.")

        LOGGER.debug(f"Expanding {self.deadline_10_2_installer_deadline_client}...")
        ret = pathlib.Path(
            self.deadline_10_2_installer_deadline_client.expanduser()  # pylint: disable=E1101
            .as_posix()
            .format(
                **{
                    "FEATURE": self.feature_name,
                    **self.env,
                }
            )
        )
        return ret

    @property
    def deadline_10_2_installer_deadline_repository_expanded(self) -> pathlib.Path:
        LOGGER.debug(f"{self.env = }")
        if self.env is None:
            raise KeyError("`env` is `None`.")

        LOGGER.debug(f"Expanding {self.deadline_10_2_installer_deadline_repository}...")
        ret = pathlib.Path(
            self.deadline_10_2_installer_deadline_repository.expanduser()  # pylint: disable=E1101
            .as_posix()
            .format(
                **{
                    "FEATURE": self.feature_name,
                    **self.env,
                }
            )
        )
        return ret

    @property
    def deadline_10_2_repository_install_destination_expanded(self) -> pathlib.Path:
        LOGGER.debug(f"{self.env = }")
        if self.env is None:
            raise KeyError("`env` is `None`.")

        LOGGER.debug(
            f"Expanding {self.deadline_10_2_repository_install_destination}..."
        )
        ret = pathlib.Path(
            self.deadline_10_2_repository_install_destination.expanduser()  # pylint: disable=E1101
            .as_posix()
            .format(
                **{
                    "FEATURE": self.feature_name,
                    **self.env,
                }
            )
        )
        return ret

    @property
    def deadline_10_2_repository_work_dir_expanded(self) -> pathlib.Path:
        LOGGER.debug(f"{self.env = }")
        if self.env is None:
            raise KeyError("`env` is `None`.")

        LOGGER.debug(f"Expanding {self.deadline_10_2_repository_work_dir}...")
        ret = pathlib.Path(
            self.deadline_10_2_repository_work_dir.expanduser()  # pylint: disable=E1101
            .as_posix()
            .format(
                **{
                    "FEATURE": self.feature_name,
                    **self.env,
                }
            )
        )
        return ret

    @property
    def deadline_10_2_database_install_destination_expanded(self) -> pathlib.Path:
        LOGGER.debug(f"{self.env = }")
        if self.env is None:
            raise KeyError("`env` is `None`.")

        LOGGER.debug(f"Expanding {self.deadline_10_2_database_install_destination}...")
        ret = pathlib.Path(
            self.deadline_10_2_database_install_destination.expanduser()  # pylint: disable=E1101
            .as_posix()
            .format(
                **{
                    "FEATURE": self.feature_name,
                    **self.env,
                }
            )
        )
        return ret


if __name__ == "__main__":
    CONFIG_STR: str = Config.get_docs()
else:
    import yaml

    schema: Dict = Config.model_json_schema(mode="serialization")
    properties: Dict = schema.get("properties", {})

    CONFIG_STR: str = yaml.dump(properties)
