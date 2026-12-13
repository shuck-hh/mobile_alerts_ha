"""Async client for the reverse-engineered Mobile Alerts dashboard API."""

from __future__ import annotations

import asyncio
import hashlib
import json
import urllib.error
import urllib.request
from datetime import datetime, timezone
from typing import Any, Sequence

API_URL = "https://www.data199.com/api/v1/dashboard"
_REQUEST_SALT = "uvh2r1qmbqk8dcgv0hc31a6l8s5cnb0ii7oglpfj"
_USER_AGENT = "remotemonitor/478 CFNetwork/1485 Darwin/23.1.0"


class MobileAlertsError(Exception):
    """Base exception for Mobile Alerts API errors."""


class MobileAlertsConnectionError(MobileAlertsError):
    """The API could not be reached."""


class MobileAlertsAccessDeniedError(MobileAlertsError):
    """The API denied the request with HTTP 403."""


class MobileAlertsHTTPError(MobileAlertsError):
    """The API returned an unsuccessful HTTP status."""

    def __init__(self, status_code: int, response_body: str) -> None:
        self.status_code = status_code
        self.response_body = response_body
        super().__init__(f"Mobile Alerts API returned HTTP {status_code}")


class MobileAlertsResponseError(MobileAlertsError):
    """The API response could not be decoded as JSON."""


class MobileAlertsClient:
    """Fetch sensor readings from the Mobile Alerts cloud API.

    The request format and MD5 signature follow the protocol described in
    ``examples/explaining.md`` and the Node-RED implementation.

    Home Assistant code can use the async API directly::

        client = MobileAlertsClient(["sensor-id"])
        readings = await client.fetch_data()
    """

    def __init__(
        self,
        sensor_ids: Sequence[str],
        *,
        phone_id: str = "Unknown",
        language: str = "en",
        timezone_offset: int | None = None,
        use_12_hour_clock: bool = False,
        use_celsius: bool = True,
        use_millimeters: bool = True,
        wind_speed_unit: int = 0,
        timeout: float = 30,
    ) -> None:
        if not sensor_ids or any(not sensor_id for sensor_id in sensor_ids):
            raise ValueError("At least one non-empty sensor ID is required")
        if wind_speed_unit not in range(4):
            raise ValueError("wind_speed_unit must be between 0 and 3")
        if timeout <= 0:
            raise ValueError("timeout must be positive")

        self.sensor_ids = tuple(sensor_ids)
        self.phone_id = phone_id
        self.language = language
        self.timezone_offset = (
            self._local_timezone_offset() if timezone_offset is None
            else timezone_offset
        )
        self.use_12_hour_clock = use_12_hour_clock
        self.use_celsius = use_celsius
        self.use_millimeters = use_millimeters
        self.wind_speed_unit = wind_speed_unit
        self.timeout = timeout

    @staticmethod
    def _local_timezone_offset() -> int:
        offset = datetime.now().astimezone().utcoffset()
        return int(offset.total_seconds() // 60) if offset is not None else 0

    def build_request_data(self, *, timestamp: int | None = None) -> bytes:
        """Build the form body; timestamp can be fixed in tests."""
        timestamp = (
            int(datetime.now(timezone.utc).timestamp())
            if timestamp is None else timestamp
        )
        parameters = [
            ("devicetoken", "empty"),
            ("vendorid", "44511524-8F90-49C1-A8F0-BAE5FE3EDF48"),
            ("phoneid", self.phone_id),
            ("version", "1.52"),
            ("build", "278"),
            ("executable", "Mobile Alerts"),
            ("bundle", "de.synertronixx.remotemonitor"),
            ("lang", self.language),
            ("timezoneoffset", str(self.timezone_offset)),
            ("timeampm", str(self.use_12_hour_clock).lower()),
            ("usecelsius", str(self.use_celsius).lower()),
            ("usemm", str(self.use_millimeters).lower()),
            ("speedunit", str(self.wind_speed_unit)),
            ("timestamp", str(timestamp)),
        ]

        unsigned_body = "&".join(
            f"{name}={value}" for name, value in parameters
        )
        signature_input = (unsigned_body + _REQUEST_SALT)
        signature_input = (
            signature_input.replace("-", "")
            .replace(",", "")
            .replace(".", "")
            .lower()
        )
        request_token = hashlib.md5(
            signature_input.encode("utf-8")
        ).hexdigest()

        parameters.extend([
            ("requesttoken", request_token),
            ("deviceids", ",".join(self.sensor_ids)),
            (
                "measurementcounts",
                ",".join(
                    "" if self._is_rain_sensor(sensor_id) else "1"
                    for sensor_id in self.sensor_ids
                ),
            ),
        ])
        body = "&".join(f"{name}={value}" for name, value in parameters)
        return body.encode("utf-8")

    @staticmethod
    def _is_rain_sensor(sensor_id: str) -> bool:
        try:
            return int(sensor_id[:2]) == 0x8
        except ValueError:
            return False

    async def fetch_data(self) -> Any:
        """Fetch and decode the API response without blocking the event loop."""
        return await asyncio.to_thread(self._fetch_data_sync)

    def _fetch_data_sync(self) -> Any:
        request = urllib.request.Request(
            API_URL,
            data=self.build_request_data(),
            headers={
                "User-Agent": _USER_AGENT,
                "Accept-Language": self.language,
                "Content-Type": (
                    "application/x-www-form-urlencoded; charset=utf-8"
                ),
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                response_body = response.read()
        except urllib.error.HTTPError as error:
            error_body = error.read().decode("utf-8", errors="replace")
            if error.code == 403:
                raise MobileAlertsAccessDeniedError(
                    "Mobile Alerts API denied the request (HTTP 403)"
                ) from error
            raise MobileAlertsHTTPError(error.code, error_body) from error
        except (urllib.error.URLError, TimeoutError, OSError) as error:
            raise MobileAlertsConnectionError(
                f"Could not connect to Mobile Alerts API: {error}"
            ) from error

        try:
            response_text = response_body.decode("utf-8")
            return json.loads(response_text)
        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            raise MobileAlertsResponseError(
                "Mobile Alerts API returned invalid JSON"
            ) from error
