from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.const import PERCENTAGE, UnitOfTemperature
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.util import dt as dt_util

from .coordinator import MobileAlertsCoordinator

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

DOMAIN = "mobile_alerts"

# Mapping of JSON-Schlüssel to Home-Assistant-Eigenschaften
SENSOR_TYPES = {
    "t1": {
        "name": _("Temperatur"),
        "device_class": SensorDeviceClass.TEMPERATURE,
        "unit": UnitOfTemperature.CELSIUS,
    },
    "t2": {
        "name": _("Temperatur 2"),
        "device_class": SensorDeviceClass.TEMPERATURE,
        "unit": UnitOfTemperature.CELSIUS,
    },
    "h": {
        "name": _("Luftfeuchtigkeit"),
        "device_class": SensorDeviceClass.HUMIDITY,
        "unit": PERCENTAGE,
    },
    "wd": {
        "name": _("Windrichtung"),
        "device_class": None,
        "unit": "°",
        "icon": "mdi:compass",
    },
    "ws": {
        "name": _("Windgeschwindigkeit"),
        "device_class": SensorDeviceClass.WIND_SPEED,
        "unit": "km/h",
    },
    "wg": {
        "name": _("Windböe"),
        "device_class": SensorDeviceClass.WIND_SPEED,
        "unit": "km/h",
    },
    "rt": {
        "name": _("Regenmenge (letzte 24 Stunden)"),
        "device_class": SensorDeviceClass.PRECIPITATION,
        "unit": "mm",
    },
}


async def async_setup_entry(
    hass: HomeAssistant, entry, async_add_entities: AddEntitiesCallback
):
    """Setup found devices."""
    coordinator: MobileAlertsCoordinator = hass.data[DOMAIN][entry.entry_id]
    entities = []

    # Über alle abgerufenen Geräte iterieren
    for device_id, device_data in coordinator.data.items():
        measurements = device_data.get("measurements", [])
        if not measurements:
            continue

        latest = measurements[0]
        is_rain_sensor = device_data.get("devicetypeid") in (8, "8")

        # Prüfen, welche unserer bekannten Messwerte (t1, t2, h) das Gerät liefert
        for key in SENSOR_TYPES:
            if key in latest or (key == "rt" and is_rain_sensor and "r" in latest):
                entities.append(MobileAlertsSensor(coordinator, device_id, key))

    async_add_entities(entities)


class MobileAlertsSensor(CoordinatorEntity, SensorEntity):
    """Represents a single Value of a sensor."""

    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_has_entity_name = True

    def __init__(
        self, coordinator: MobileAlertsCoordinator, device_id: str, sensor_key: str
    ):
        super().__init__(coordinator)
        self.device_id = device_id
        self.sensor_key = sensor_key

        sensor_info = SENSOR_TYPES[sensor_key]
        device_name = self.coordinator.data[device_id].get("name", device_id)

        self._attr_unique_id = f"{device_id}_{sensor_key}"
        self._attr_name = sensor_info["name"]
        self._attr_device_class = sensor_info["device_class"]
        self._attr_state_class = SensorStateClass.MEASUREMENT
        self._attr_native_unit_of_measurement = sensor_info["unit"]
        if "icon" in sensor_info:
            self._attr_icon = sensor_info["icon"]

        # Gruppiert alle Sensoren eines Geräts sauber auf einer Geräteseite in HA
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, device_id)},
            name=device_name,
            manufacturer="Mobile Alerts",
            model=f"Typ {self.coordinator.data[device_id].get('devicetypeid', _('Unbekannt'))}",
        )

    @property
    def native_value(self):
        """Reads the new value from coordinator"""
        device_data = self.coordinator.data.get(self.device_id, {})
        measurements = device_data.get("measurements", [])
        if measurements:
            if self.sensor_key == "rt":
                rain_measurements = []
                for measurement in measurements:
                    try:
                        timestamp = float(measurement["ts"])
                        rain = float(measurement["r"])
                    except (KeyError, TypeError, ValueError):
                        continue
                    rain_measurements.append((timestamp, rain))

                rain_measurements.sort()
                if not rain_measurements:
                    return None

                cutoff = dt_util.utcnow().timestamp() - 24 * 60 * 60
                current_timestamp, current_rain = rain_measurements[-1]
                if current_timestamp < cutoff:
                    return None

                previous_readings = [
                    rain for timestamp, rain in rain_measurements if timestamp <= cutoff
                ]
                if not previous_readings:
                    return None

                return round(max(0, current_rain - previous_readings[-1]), 3)

            return measurements[0].get(self.sensor_key)
        return None
