import voluptuous as vol
from homeassistant import config_entries
from homeassistant.helpers.selector import (NumberSelector, NumberSelectorConfig, NumberSelectorMode)

DOMAIN = "mobile_alerts"

DATA_SCHEMA = vol.Schema({
    vol.Required("phone_id"): str,
    vol.Required("device_ids"): str,
    vol.Required("data-interval-min", default=7): NumberSelector(
        NumberSelectorConfig(
            min=0,
            max=999,
            step=1,
            mode=NumberSelectorMode.BOX
        )
    ),
    vol.Required("data-interval-sec", default=0): NumberSelector(
        NumberSelectorConfig(
            min=0,
            max=60,
            step=1,
            mode=NumberSelectorMode.BOX
        )
    ),

})

class MobileAlertsConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Config Flow for Mobile Alerts."""
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}

        if user_input is not None:
            # Transform: comma-string -> list
            raw_ids = user_input["device_ids"]
            device_list = [d.strip().upper() for d in raw_ids.split(",") if d.strip()]
            # Convert Interval fields to integers
            user_input["data-interval-min"] = int(user_input["data-interval-min"])
            user_input["data-interval-sec"] = int(user_input["data-interval-sec"])
            
            # Test Interval fields
            if not isinstance(user_input["data-interval-min"], int):
                errors["data-interval-min"] = "NaN"
            if not isinstance(user_input["data-interval-sec"], int):
                errors["data-interval-sec"] = "NaN"
            
            # Test Device ID(s)
            if not device_list:
                errors["device_ids"] = "invalid_device_ids"
            else:
                return self.async_create_entry(
                    title=f"Mobile Alerts ({user_input['phone_id']})",
                    data={
                        "phone_id": user_input["phone_id"].strip(),
                        "device_ids": device_list,
                        "data-interval-min": user_input["data-interval-min"],
                        "data-interval-sec": user_input["data-interval-sec"]
                    },
                )

        return self.async_show_form(
            step_id="user",
            data_schema=DATA_SCHEMA,
            errors=errors,
        )
