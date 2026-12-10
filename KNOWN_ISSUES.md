<!-- TOC -->
* [Known Issues](#known-issues)
    * [MongoDB](#mongodb)
        * [Issue](#issue)
            * [Fix](#fix)
    * [Deadline Worker](#deadline-worker)
        * [Issue](#issue-1)
            * [Fix](#fix-1)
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

#### Fix

On the host:

```shell
sudo chown -R $(id -u):$(id -g) /path/to/installation/of/DeadlineDatabase10
```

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