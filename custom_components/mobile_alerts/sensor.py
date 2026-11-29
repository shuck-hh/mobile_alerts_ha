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

from .coordinator import MobileAlertsCoordinator

import gettext

language = gettext.translation("messages", localedir="locales", languages=["de-DE", "en"], fallback=True)
language.install()

DOMAIN = "mobile_alerts"

# Mapping der JSON-Schlüssel auf Home-Assistant-Eigenschaften
SENSOR_TYPES = {
    "t1": {
        "name": _("Temperatur 1"),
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
}


async def async_setup_entry(
    hass: HomeAssistant, entry, async_add_entities: AddEntitiesCallback
):
    """Richtet die Sensoren basierend auf den gefundenen Geräten ein."""
    coordinator: MobileAlertsCoordinator = hass.data[DOMAIN][entry.entry_id]
    entities = []

    # Über alle abgerufenen Geräte iterieren
    for device_id, device_data in coordinator.data.items():
        measurements = device_data.get("measurements", [])
        if not measurements:
            continue

        latest = measurements[0]

        # Prüfen, welche unserer bekannten Messwerte (t1, t2, h) das Gerät liefert
        for key in SENSOR_TYPES:
            if key in latest:
                entities.append(MobileAlertsSensor(coordinator, device_id, key))

    async_add_entities(entities)


class MobileAlertsSensor(CoordinatorEntity, SensorEntity):
    """Repräsentiert einen einzelnen Messwert eines Mobile Alerts Sensors."""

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
        self._attr_native_unit_of_measurement = sensor_info["unit"]

        # Gruppiert alle Sensoren eines Geräts sauber auf einer Geräteseite in HA
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, device_id)},
            name=device_name,
            manufacturer="Mobile Alerts",
            model=f"Typ {self.coordinator.data[device_id].get('devicetypeid', 'Unbekannt')}",
        )

    @property
    def native_value(self):
        """Liest den aktuellen Wert aus dem neuesten Measurement-Eintrag."""
        device_data = self.coordinator.data.get(self.device_id, {})
        measurements = device_data.get("measurements", [])
        if measurements:
            return measurements[0].get(self.sensor_key)
        return None
