# KissaPissa API (draft v0)

The web frontend talks to the backend on the device through these HTTP endpoints. This is round 1: only what the home screen needs.

## General rules

- Responses are JSON. Field names use `snake_case`.
- Times are strings in ISO 8601, UTC, whole seconds: `"2026-12-10T08:30:00Z"`. `T` separates the date from the time, and `Z` ("Zulu time") means UTC. The frontend converts times to Finnish time for display.
- `null` means "not known yet" or "has not happened yet". A field is never left out.
- Counts are non-negative integers.
- Errors use the HTTP status code and FastAPI's default body: `{"detail": "..."}`.

## GET /api/status

Returns everything the home screen shows.

### Fields

| Field | Type | Values | Meaning |
|---|---|---|---|
| `state` | string | `"ok"`, `"needs_cleaning"` | Box state. Never `null`. "Offline" is decided by the frontend, not returned here |
| `reasons` | array of strings | `"gas"`, `"visits"`, `"time"`, in this order, no duplicates | Why the box needs cleaning. Empty array when `state` is `"ok"` |
| `visits_today` | integer | ≥ 0 | Visits that started since 00:00 Finnish time (Europe/Helsinki) |
| `visits_since_cleaning` | integer | ≥ 0 | Visits since the last cleaning. Becomes 0 after `POST /usr/clean` |
| `visits_limit` | integer | ≥ 1 | Visit count that adds `"visits"` to `reasons` (default 10). The UI can show `visits_since_cleaning` / `visits_limit`, for example "6 / 10" |
| `visit_in_progress` | boolean | | `true` while a cat is in the box |
| `last_cleaned` | time or `null` | | Last cleaning. `null` if never cleaned |
| `last_visit` | time or `null` | | Start of the latest visit, including one in progress |
| `gas` | object | | Always present. See below |
| `updated` | time | | When the device calculated this status |

### `gas` object

| Field | Type | Values | Meaning |
|---|---|---|---|
| `valid` | boolean | | `false` during the warm-up after power-on (about 3 minutes) and when the sensor gives no signal |
| `value_v` | number or `null` | 0–5.5, 3 decimals | Sensor output voltage. `null` when `valid` is `false` |
| `baseline_v` | number or `null` | 0–5.5, 3 decimals | Reading measured after the last cleaning. `null` until it has been measured |
| `ratio` | number or `null` | 2 decimals | `value_v / baseline_v`: how much the reading has risen since the last cleaning (see "Where `gas.ratio` comes from"). `null` if either is `null` |
| `threshold_ratio` | number | > 1.0, 2 decimals | Limit for `ratio`. Never `null`. The default of 1.50 is a placeholder chosen without measurements |

### Rules between fields

- `state` is `"needs_cleaning"` exactly when `reasons` is not empty.
- `"gas"` is in `reasons` only when `gas.valid` is `true` and `gas.ratio` has stayed above `gas.threshold_ratio` for at least 60 seconds (placeholder, configurable). The gas sensor is read every 10 seconds.
- `"visits"` is in `reasons` when `visits_since_cleaning` reaches `visits_limit`.
- `"time"` is in `reasons` when 24 hours (configurable) have passed since `last_cleaned`. If the box has never been cleaned, the 24 hours count from the device's first start.
- When `gas.valid` is `false`, the gas rule is skipped; the other rules still apply.
- Visits are detected by PIR only until the scale is ready, so the counts may be too high.

### Examples

Normal state:

```json
{
  "state": "ok",
  "reasons": [],
  "visits_today": 3,
  "visits_since_cleaning": 3,
  "visits_limit": 10,
  "visit_in_progress": false,
  "last_cleaned": "2026-12-10T08:30:00Z",
  "last_visit": "2026-12-10T11:42:10Z",
  "gas": {
    "valid": true,
    "value_v": 0.612,
    "baseline_v": 0.550,
    "ratio": 1.11,
    "threshold_ratio": 1.50
  },
  "updated": "2026-12-10T12:00:00Z"
}
```

Just after power-on, never cleaned, gas sensor warming up, a cat in the box:

```json
{
  "state": "ok",
  "reasons": [],
  "visits_today": 1,
  "visits_since_cleaning": 1,
  "visits_limit": 10,
  "visit_in_progress": true,
  "last_cleaned": null,
  "last_visit": "2026-12-10T12:01:30Z",
  "gas": {
    "valid": false,
    "value_v": null,
    "baseline_v": null,
    "ratio": null,
    "threshold_ratio": 1.50
  },
  "updated": "2026-12-10T12:02:00Z"
}
```

### Where `gas.ratio` comes from

`ratio` shows how much the gas reading has risen since the last cleaning. The sensor does not calculate it; the device software does:

1. The SEN0440 (MiCS-5524) outputs a voltage of 0–5 V. Its internal resistance falls when it meets ammonia and other gases, so the voltage **rises** with more gas.
2. A 100 kΩ / 150 kΩ divider scales this to 0–3.0 V, and the MCP3002 converts it to a number from 0 to 1023 (see [Hardware-plan.md, section 6.2](Hardware-plan.md)).
3. The gas driver converts the number back to the sensor's output voltage: `value_v = raw / 1024 × 3.3 × 250 / 150`. The MCP3002 datasheet gives the output code as 1024 × V<sub>in</sub> / V<sub>DD</sub>, so the divisor is 1024, as in `tests/test_gas_sensor.py`.
4. When the box is marked as cleaned, the cleaning logic stores the first valid reading as `baseline_v`.
5. `ratio = value_v / baseline_v`. A value of 1.00 means "as clean as right after cleaning"; 1.50 means 50 % higher.

Notes:

- `ratio` is **not** a concentration in ppm. The sensor reacts to several gases (ammonia, alcohol, CO and others), and its response is not linear.
- It is **not** the datasheet's Rs/R0, which uses resistance and falls as gas rises. `ratio` uses voltage and rises.
- Comparing with a baseline taken after each cleaning cancels most of the differences between sensors and the drift caused by temperature and humidity.
- The threshold (`threshold_ratio`, default 1.50) is a placeholder chosen without measurements. It will be replaced by a value calibrated from readings in the real litter box.

### Where the visit fields come from

Until the scale is ready, visits are detected from the PIR sensor alone. The PIR output goes **high** when it detects motion and stays high while motion continues. After the last motion it stays high for a fixed **on-time** (`T_on`), then goes low and ignores new motion for about 2.3 seconds (datasheet of the S16-L221D chip on the Grove mini PIR).

The device stores every change of the PIR output (rising and falling edges, with their times) and derives visits from them:

- A visit **starts** at a rising edge when no visit is in progress. The camera is started only at this point, not at later rising edges of the same visit.
- If the output rises again within `GAP` seconds after a falling edge, it belongs to the same visit, because a cat can sit still long enough for the output to drop.
- Otherwise the visit **ends**. Its end time is the last falling edge minus `T_on`, which is close to the time of the last motion.

| Parameter | Value | Source |
|---|---|---|
| `T_on` | to be measured (s) | PIR test: wave once, then time how long the output stays high |
| `GAP` | 60 s, placeholder | To be tuned against the manual visit log |

PIR-only counts may be too high: a cat looking in without entering, or a person passing by, can start a visit. When the scale is added, the detection changes inside the device, but the API fields and their format stay the same.

## POST /usr/clean

Marks the box as cleaned (F1.4). Records the cleaning time, resets `visits_since_cleaning` to 0, and measures a new gas baseline once the reading is valid.

- **Request:** no body.
- **Response:** `200 OK` with the new status, in the same format as `GET /api/status`.

```json
{
  "state": "ok",
  "reasons": [],
  "visits_today": 6,
  "visits_since_cleaning": 0,
  "visits_limit": 10,
  "visit_in_progress": false,
  "last_cleaned": "2026-12-10T18:15:00Z",
  "last_visit": "2026-12-10T17:50:00Z",
  "gas": {
    "valid": true,
    "value_v": 0.840,
    "baseline_v": null,
    "ratio": null,
    "threshold_ratio": 1.50
  },
  "updated": "2026-12-10T18:15:00Z"
}
```

`baseline_v` is `null` right after cleaning, until the new baseline has been measured.

## GET /usr/nh3

Returns the gas threshold (F1.3).

```json
{"threshold_ratio": 1.50}
```

## PUT /usr/nh3

Changes the gas threshold.

- **Request:** `{"threshold_ratio": 1.80}`
- **Response:** `200 OK` with the stored value, in the same format as `GET /usr/nh3`.
- **Error:** `422` if `threshold_ratio` is missing, not a number, or not greater than 1.0.

## Decisions

- "Today" starts at 00:00 Finnish time.
- If the box has never been cleaned, the 24-hour rule counts from the device's first start.
- The status returns `visits_limit`, so the UI can show progress.
- The gas ratio must stay above the threshold for 60 seconds (placeholder) before it counts.

## Open questions

1. Is 60 seconds the right time for the gas rule? (To be checked with real readings.)
2. Is a `GAP` of 60 seconds right for merging PIR signals into one visit? (To be tuned against the manual visit log.)
3. What is the PIR's on-time `T_on`? (To be measured.)
