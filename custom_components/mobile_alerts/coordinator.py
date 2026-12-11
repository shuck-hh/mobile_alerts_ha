import asyncio
from datetime import timedelta
import logging

from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import (
    DataUpdateCoordinator,
    UpdateFailed,
)

from .lib import MobileAlertsClient

import gettext
from pathlib import Path

_LOCALE_DIR = Path(__file__).resolve().parent / "locales"
language = gettext.translation(
    "messages",
    localedir=str(_LOCALE_DIR),
    languages=["de-DE", "en", "fr"],
    fallback=True,
)
language.install()

_LOGGER = logging.getLogger(__name__)


class MobileAlertsCoordinator(DataUpdateCoordinator):
    """Coordinator for Mobile Alerts."""

    def __init__(self, hass: HomeAssistant, entry):
        self.client = MobileAlertsClient(
            entry.data["device_ids"],
            phone_id=entry.data["phone_id"],
            language="de",
        )

        interval = timedelta(
            minutes=entry.data.get("data-interval-min", 7),
            seconds=entry.data.get("data-interval-sec", 0),
        )
        if interval.total_seconds() <= 0:
            interval = timedelta(minutes=7)

        super().__init__(
            hass,
            _LOGGER,
            name="Mobile Alerts",
            update_interval=timedelta(minutes=entry.data["data-interval-min"], seconds=entry.data["data-interval-sec"]),
        )

    async def _async_update_data(self):
        try:
            async with asyncio.timeout(15):
                raw_data = await self.client.fetch_data()

                if not raw_data or not raw_data.get("success"):
                    raise UpdateFailed(_("API meldet keinen Erfolg"))

                devices = raw_data.get("result", {}).get("devices", [])
                # list -> dict.: { "063D2B808FDA": { ...device_data... } }
                return {dev["deviceid"]: dev for dev in devices}

        except TimeoutError as err:
            raise UpdateFailed(_("Zeitüberschreitung bei Mobile Alerts")) from err
        except Exception as err:
            raise UpdateFailed(_(f"Fehler beim Datenabruf: {err}")) from err
