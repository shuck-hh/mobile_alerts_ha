from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .coordinator import MobileAlertsCoordinator

import gettext

language = gettext.translation("messages", localedir="locales", languages=["de-DE", "en"], fallback=True)
language.install()

DOMAIN = "mobile_alerts"


async def async_setup_entry(
    hass: HomeAssistant, entry, async_add_entities: AddEntitiesCallback
):
    """Richtet die binären Sensoren (Batteriewarnung) ein."""
    coordinator: MobileAlertsCoordinator = hass.data[DOMAIN][entry.entry_id]
    entities = []

    for device_id, device_data in coordinator.data.items():
        if "lowbattery" in device_data:
            entities.append(MobileAlertsBatterySensor(coordinator, device_id))

    async_add_entities(entities)


class MobileAlertsBatterySensor(CoordinatorEntity, BinarySensorEntity):
    """Repräsentiert die Batteriewarnung eines Mobile Alerts Geräts."""

    _attr_device_class = BinarySensorDeviceClass.BATTERY
    _attr_has_entity_name = True
    _attr_name = _("Batterie OK?")

    def __init__(self, coordinator: MobileAlertsCoordinator, device_id: str):
        super().__init__(coordinator)
        self.device_id = device_id
        device_name = self.coordinator.data[device_id].get("name", device_id)

        self._attr_unique_id = f"{device_id}_lowbattery"

        # Verknüpft den Batterie-Sensor mit demselben Gerät wie in sensor.py
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, device_id)},
            name=device_name,
            manufacturer="Mobile Alerts",
            model=f"Typ {self.coordinator.data[device_id].get('devicetypeid', 'Unbekannt')}",
        )

    @property
    def is_on(self) -> bool | None:
        """Gibt True zurück, wenn die Batterie schwach ist."""
        device_data = self.coordinator.data.get(self.device_id, {})
        return device_data.get("lowbattery")
