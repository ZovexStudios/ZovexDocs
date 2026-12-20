# Resource profiles

> **Available since:** 0.1.0 · **Platforms:** Windows x64

The Adaptive Resource Manager detects the machine and turns a **profile** into concrete budgets: worker threads, frame cap, shadow quality, script instruction budget and memory budgets.

## Machine detection

Everything is measured; nothing is guessed from vendor names:

- the CPU name, logical CPUs, and performance/efficiency cores on hybrid CPUs;
- caches and RAM;
- the OS version and power status (battery, battery saver);
- VRAM size and budget, once a GPU device exists.

A value the OS does not provide is reported as `"unavailable"`, never invented. `resources_info` and the editor's Profiler tab show the report.

## Profiles

Set the profile in the project (`"resources": {"profile": "balanced"}`), from the editor toolbar, or with `resources_set_profile`. It takes effect immediately and is saved in the project.

| Profile | Worker threads | Frame cap | Shadow quality (0–3) | Script instructions per call | Memory budgets |
|---|---|---|---|---|---|
| `minimum` | 2 | 30 fps | 0 (off) | 1 M | 1/4 RAM, 1/4 VRAM |
| `balanced` | performance (or physical) cores | VSync | 2 | 10 M | 1/2 RAM, 3/4 VRAM |
| `quality` | physical cores | VSync | 3 | 10 M | 3/5 RAM, 9/10 VRAM |
| `maximum` | all logical CPUs | uncapped | 3 | 50 M | 3/4 RAM, all VRAM |
| `battery_saver` | efficiency cores (at most 4) or 2 | 30 fps | 1 | 2 M | 1/4 RAM, 1/2 VRAM |
| `server` | all logical CPUs | 60 Hz | 0, rendering off | 50 M | 3/4 RAM, no GPU |
| `adaptive` | like balanced | VSync | starts at 2, then adjusted | 10 M | like balanced |
| `custom` | from `resources.custom` | | | | |

One logical CPU is always left for the main loop.

The quality step also sets the shadow map, the shadow cascades, bloom and FXAA ([Quality](../rendering/overview.md#quality)). `resources_info` reports them.

## Custom profile

`custom` starts from `balanced` and overrides the fields you give. Values are clamped to safe ranges.

```json
"resources": {
  "profile": "custom",
  "custom": {
    "worker_threads": 3,
    "frame_cap": 40,
    "quality": 1,
    "frame_target_ms": 25,
    "script_instructions_per_call": 5000000
  }
}
```

| Field | Range |
|---|---|
| `worker_threads` | 1–256 |
| `frame_cap` | frames per second; `0` or `null` = uncapped |
| `quality` | 0–3 |
| `frame_target_ms` | 1–1000 |
| `script_instructions_per_call` | 10,000–1,000,000,000 |

## Adaptive profile

`adaptive` measures the 90th-percentile frame time of each 60-frame window:

- it **lowers** quality by one step at once when the frame time is more than 10% over the target;
- it **raises** quality by one step only after 3 windows in a row under 70% of the target.

## Limitations

- Memory budgets are measured and reported, but not enforced; the engine does not evict resources when a budget is exceeded.
