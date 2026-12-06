# Module 2 code

| Folder | Use |
| --- | --- |
| [payload_logger/](payload_logger/README.md) | The payload logger: MAVLink reader, distance trigger, camera, CSV writer. Also the log checker (`tools/check_log.py`), link check, fault planter and systemd unit. Reused by Modules 4, 6 and 7 |
| `sensor_bench/` | `gps_scatter.py`: GPS scatter from a telemetry log or a CSV of positions (Lesson 1) |

Run every test from this folder, on a laptop, with no hardware:

```
python3 -m venv .venv && . .venv/bin/activate
pip install -r payload_logger/requirements.txt
python -m pytest
```

Expected: 39 passed, 4 skipped. The 4 skipped tests are learner exercises. Turn them on with `LEARNER=1` once you have finished the `TODO(learner)` items in `payload_logger/payload_logger/config.py`.
