<!-- TOC -->
* [Known Issues](#known-issues)
    * [MongoDB](#mongodb)
        * [Issue](#issue)
            * [Reason](#reason)
            * [Fix](#fix)
    * [Deadline Worker](#deadline-worker)
        * [Issue](#issue-1)
            * [Fix](#fix-1)
* [Newt/Panglin-CLI](#newtpanglin-cli)
<!-- TOC -->

---

# Known Issues

---

## MongoDB

### Issue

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

#### Reason

```
$ stat /data/local/.openstudiolandscapes/.landscapes/.persistent/OpenStudioLandscapes-Deadline-10-2/data/opt/Thinkbox/DeadlineDatabase10
  File: /data/local/.openstudiolandscapes/.landscapes/.persistent/OpenStudioLandscapes-Deadline-10-2/data/opt/Thinkbox/DeadlineDatabase10
  Size: 16384           Blocks: 32         IO Block: 4096   directory
Device: 801h/2049d      Inode: 67371035    Links: 5
Access: (0775/drwxrwxr-x)  Uid: (  101/systemd-network)   Gid: (65534/ nogroup)
Access: 2026-12-03 17:32:32.563520223 +0000
Modify: 2026-12-10 12:18:54.437610010 +0000
Change: 2026-12-10 12:19:52.754554119 +0000
 Birth: 2026-03-21 07:04:22.408614764 +0000
```

#### Fix

On the host (not inside container):

```shell
sudo chown -R $(id -u):$(id -g) /data/local/.openstudiolandscapes/.landscapes/.persistent/OpenStudioLandscapes-Deadline-10-2/data/opt/Thinkbox/DeadlineDatabase10
```

This always seems to happen after re-deployment.

---

## Deadline Worker

### Issue

```
# on lenovo:
2026-12-05 12:51:41:  0: STDOUT: /data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_31/Poster/Image1014.png: Permission denied
2026-12-05 12:51:41:  0: STDOUT: Error: Render error (Permission denied) cannot save: '/data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_31/Poster/Image1014.png'
2026-12-05 12:51:41:  0: STDOUT: /data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_31/AnD/Image1014.png: Permission denied
2026-12-05 12:51:41:  0: STDOUT: Error: Render error (Permission denied) cannot save: '/data/share/projects/ayon/MovieNight/shot/work/rendering/render/BadSanta_test_31/AnD/Image1014.png'
2026-12-05 12:51:41:  0: STDOUT: IMB_exr_begin_write: ERROR: Permission denied.
2026-12-05 12:51:41:  0: STDOUT: Time: 01:02.80 (Saving: 00:00.00)
2026-12-05 12:51:41:  0: STDOUT: Traceback (most recent call last):
2026-12-05 12:51:41:  0: STDOUT:   File "/data/share/tools/AYON-deps/addons/blender_1.1.9/ayon_blender/blender_addon/addons/loom.py", line 4214, in execute
2026-12-05 12:51:41:  0: STDOUT:     self.start_render(scn, frame_number, silent=True)
2026-12-05 12:51:41:  0: STDOUT:   File "/data/share/tools/AYON-deps/addons/blender_1.1.9/ayon_blender/blender_addon/addons/loom.py", line 4047, in start_render
2026-12-05 12:51:41:  0: STDOUT:     bpy.ops.render.render(write_still=True)
2026-12-05 12:51:41:  0: STDOUT:   File "/data/share/tools/blender-4.4.3-linux-x64/4.4/scripts/modules/bpy/ops.py", line 109, in __call__
2026-12-05 12:51:41:  0: STDOUT:     ret = _op_call(self.idname_py(), kw)
```

#### Fix

None yet.

Check `/data/local/.openstudiolandscapes/.landscapes/2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer/OpenStudioLandscapes-Deadline-10-2-Worker/docker_compose/docker-compose.yml`
[OpenStudioLandscapes_Deadline_10_2_Worker/compose](https://openstudiolandscapes.meemoo.ch/assets/OpenStudioLandscapes_Deadline_10_2_Worker/compose)

```
user: "${UID}:${GID}"
# => map to user:user (1000:1000)
```

# Newt/Panglin-CLI

```
Name	Image	State	Networks	Hostname/IP	Labels	Ports	Actions
deadline-webservice-runner-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
registry.meemoo.lan:5000/openstudiolandscapes/openstudiolandscapes_deadline_10_2_build_docker_image_client:2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	running
	
OpenStudioLandscapes_Deadline_10_2.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.26.0.7
	11 labels	
8899
	Select
deadline-rcs-runner-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
registry.meemoo.lan:5000/openstudiolandscapes/openstudiolandscapes_deadline_10_2_build_docker_image_client:2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	running
	
OpenStudioLandscapes_Deadline_10_2.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.26.0.5
	11 labels	
8888
	Select
dagster.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
registry.meemoo.lan:5000/openstudiolandscapes/openstudiolandscapes_dagster_build_docker_image:2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	running
	
OpenStudioLandscapes_Dagster.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.23.0.3
	11 labels	
3006
	Select
grafana.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
docker.io/grafana/grafana:latest-ubuntu
	running
	
OpenStudioLandscapes_Grafana.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.27.0.5
	13 labels	
3000
	Select
kitsu.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
registry.meemoo.lan:5000/openstudiolandscapes/openstudiolandscapes_kitsu_build_docker_image:2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	running
	
OpenStudioLandscapes_Kitsu.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.20.0.4
	13 labels	
1080
80
	Select
server.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
ynput/ayon:latest
	running
	
OpenStudioLandscapes_Ayon.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.21.0.4
	20 labels	
5000
	Select
mongo-express-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
docker.io/mongo-express
	running
	
OpenStudioLandscapes_Deadline_10_2.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.26.0.4
	10 labels	
8081
	Select
nuke-rlm-8.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
registry.meemoo.lan:5000/openstudiolandscapes/openstudiolandscapes_nukerlm_8_build_docker_image:2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	running
	
OpenStudioLandscapes_NukeRLM_8.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.28.0.2
	11 labels	
4101
45045
+1 more
	Select
openstudiolandscapes-postgres-dagster.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
docker.io/postgres:17.12
	running
	
OpenStudioLandscapes_Dagster.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.23.0.2
	10 labels	
5432
	Select
postgres.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
postgres:17
	running
	
OpenStudioLandscapes_Ayon.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.21.0.3
	10 labels	
5432
	Select
redis.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
redis:alpine
	running
	
OpenStudioLandscapes_Ayon.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.21.0.2
	10 labels	
6379
	Select
prometheus.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
docker.io/prom/prometheus:main
	running
	
OpenStudioLandscapes_Grafana.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.27.0.2
	20 labels	
9090
	Select
flamenco-manager.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
registry.meemoo.lan:5000/openstudiolandscapes/openstudiolandscapes_flamenco_build_docker_image:2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	running
	
OpenStudioLandscapes_Flamenco.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.22.0.2
	11 labels	
8080
	Select
loki.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
docker.io/grafana/loki:latest
	running
	
OpenStudioLandscapes_Grafana.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.27.0.4
	10 labels	
3100
	Select
filebrowser.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
docker.io/filebrowser/filebrowser
	running
	
OpenStudioLandscapes_filebrowser.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.19.0.2
	15 labels	
80
	Select
pangolin-cli-default.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
docker.io/fosrl/pangolin-cli:latest
	running
	
OpenStudioLandscapes_Dagster.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
OpenStudioLandscapes_Deadline_10_2.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
OpenStudioLandscapes_Flamenco.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
OpenStudioLandscapes_Grafana.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
OpenStudioLandscapes_Kitsu.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
OpenStudioLandscapes_NukeRLM_8.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
OpenStudioLandscapes_filebrowser.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
pangolin_cli_network.compose_scope-default.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.23.0.4
	21 labels	
2112
	Select
alloy-default.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
registry.meemoo.lan:5000/openstudiolandscapes/openstudiolandscapes_grafana_build_docker_image_alloy:2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	running
	
OpenStudioLandscapes_Dagster.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
OpenStudioLandscapes_Deadline_10_2.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
OpenStudioLandscapes_Flamenco.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
OpenStudioLandscapes_Grafana.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
OpenStudioLandscapes_Kitsu.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
OpenStudioLandscapes_NukeRLM_8.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
OpenStudioLandscapes_filebrowser.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.23.0.5
	13 labels	
12345
	Select
mongodb-10-2.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
docker.io/mongodb/mongodb-community-server:4.4-ubuntu2004
	running
	
OpenStudioLandscapes_Deadline_10_2.compose_networks_network.2026-01-21_17-22-54__seasoned-jelly-wholesale-mixer
	
172.26.0.2
	18 labels	
21017
27017
	Select
openstudiolandscapes-dagster-postgres
	
docker.io/postgres:17
	running
	
network_openstudiolandscapes-dagster-postgres
	
172.18.0.2
	10 labels	
5432
	Select
```