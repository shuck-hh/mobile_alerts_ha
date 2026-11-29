# Mobile Alerts API client

This vibecoded library is a small, dependency-free Python client for the reverse-engineered
Mobile Alerts dashboard API. It builds and signs the request body,
submits one or more sensor IDs, and returns the server response decoded from
JSON.

The request format is based on [examples/explaining.md](examples/explaining.md)
and the Node-RED implementation in [examples/example-js.js](examples/example-js.js).
The API is undocumented and may change without notice.

## Requirements

- Python 3.10 or newer
- Network access to `www.data199.com`

The library uses only Python's standard library. No package installation is
required.

## Basic usage

From the `extension` directory, import the client and await `fetch_data`:

```python
import asyncio

from lib import MobileAlertsClient


async def main():
    client = MobileAlertsClient(["YOUR_SENSOR_ID"])
    data = await client.fetch_data()
    print(data)


asyncio.run(main())
```

In Home Assistant, call `fetch_data()` from async integration code and retain
the returned JSON data for your coordinator or entities. The request runs
without blocking the event loop.

## Configuration

Pass sensor IDs as the first argument. The client also accepts keyword
configuration:

```python
client = MobileAlertsClient(
    ["YOUR_SENSOR_ID", "ANOTHER_SENSOR_ID"],
    phone_id="Unknown",
    language="en",
    timezone_offset=60,
    use_12_hour_clock=False,
    use_celsius=True,
    use_millimeters=True,
    wind_speed_unit=0,
    timeout=30,
)
```

| Option | Default | Description |
| --- | --- | --- |
| `sensor_ids` | Required | Non-empty sequence of sensor IDs to request. |
| `phone_id` | `"Unknown"` | Phone identifier sent to the API. |
| `language` | `"en"` | Language preference; also used for the `Accept-Language` header. |
| `timezone_offset` | Local offset | Offset from UTC in minutes, matching the API's request parameter. |
| `use_12_hour_clock` | `False` | Send the `timeampm` preference. |
| `use_celsius` | `True` | Request Celsius rather than Fahrenheit. |
| `use_millimeters` | `True` | Request millimeters rather than inches. |
| `wind_speed_unit` | `0` | Wind units: `0` m/s, `1` km/h, `2` mph, or `3` knots. |
| `timeout` | `30` | Network timeout in seconds. |

Empty sensor IDs, invalid wind unit values, and non-positive timeouts raise
`ValueError`.

## Request behavior

The client posts to `https://www.data199.com/api/v1/dashboard`. It creates a
timestamped request body using the Mobile Alerts app parameters and calculates
the `requesttoken` MD5 signature over the request settings and documented salt.
Sensor IDs are appended after signing, as in the supplied examples.

Measurement counts are included per sensor: rain sensors whose first two ID
characters parse as decimal `8` receive an empty count (all measurements);
other sensors receive a count of `1`.

For testing or inspecting the generated request body, use
`client.build_request_data(timestamp=...)`. The optional timestamp makes a
request reproducible; normal calls use the current UTC Unix timestamp.

## Errors

`fetch_data()` returns the decoded JSON value. It does not impose a schema on
the response, so callers should validate the fields they need. API and network
failures raise exceptions rather than returning an empty or success-shaped
fallback:

- `MobileAlertsAccessDeniedError`: HTTP 403.
- `MobileAlertsHTTPError`: another unsuccessful HTTP status; includes
  `status_code` and `response_body` attributes.
- `MobileAlertsConnectionError`: connection, URL, or timeout failure.
- - `MobileAlertsResponseError`: response body is not valid JSON.
- `MobileAlertsError`: common base class for the client-specific exceptions.

Example:

```python
from lib import (
    MobileAlertsAccessDeniedError,
    MobileAlertsClient,
    MobileAlertsError,
)

client = MobileAlertsClient(["YOUR_SENSOR_ID"])

try:
    data = await client.fetch_data()
except MobileAlertsAccessDeniedError:
    # Handle an API access-denied response.
    raise
except MobileAlertsError:
    # Log or handle another API/client failure.
    raise
```

## Tests

Run the unit tests from the `extension` directory:

```sh
python -m unittest discover -s tests -v
```

The tests cover request signing and fields, JSON decoding, input validation,
and HTTP error mapping. They do not make a live request to the API.
