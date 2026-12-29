import re

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.helpers.selector import (
    NumberSelector, 
    NumberSelectorConfig, 
    NumberSelectorMode,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode
)

DOMAIN = "mobile_alerts"

DATA_SCHEMA = vol.Schema({
    vol.Required("phone_id"): str,
    vol.Required("device_ids"): SelectSelector(
        SelectSelectorConfig(
            options=[],
            multiple=True,
            custom_value=True,
            mode=SelectSelectorMode.DROPDOWN
        )
    ),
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
            max=59,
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
            phone_id = user_input["phone_id"].strip()
            
            # Transform: comma-string -> list
            raw_device_ids = user_input["device_ids"]
            device_list = [d.strip().upper() for d in raw_device_ids if d.strip()]
            device_list = list(dict.fromkeys(device_list))
            
            # Check every device ID
            invalid_device_ids = False
            for id in device_list:
                if re.fullmatch(r"[0-9A-Fa-f]{12}", id) is None:
                    errors["device_ids"] = "invalid_device_ids"
                    invalid_device_ids = True

            # Check the phone ID
            invalid_phone_id = re.fullmatch(r"[0-9A-Fa-f]{12}", phone_id) is None
            if invalid_phone_id:
                errors["phone_id"] = "invalid_phone_id"
            try:
                interval_min = int(user_input["data-interval-min"])
                interval_sec = int(user_input["data-interval-sec"])
            except (TypeError, ValueError, OverflowError):
                interval_min = -1
                interval_sec = -1

            user_input["data-interval-min"] = interval_min
            user_input["data-interval-sec"] = interval_sec

            if interval_min < 0 or interval_sec < 0 or interval_sec > 59:
                errors["data-interval-min"] = "NaN"
                errors["data-interval-sec"] = "NaN"
            elif interval_min == 0 and interval_sec == 0:
                errors["data-interval-min"] = "NaN"
                errors["data-interval-sec"] = "NaN"
            elif interval_min >= 0 and interval_sec >= 0 and interval_sec <= 59:
                if interval_min > 0 or interval_sec > 0:
                    if not device_list or invalid_device_ids:
                        errors["device_ids"] = "invalid_device_ids"
                    elif invalid_phone_id:
                        errors["phone_id"] = "invalid_phone_id"
                    else:
                        return self.async_create_entry(
                            title=f"Mobile Alerts ({phone_id})",
                            data={
                                "phone_id": phone_id,
                                "device_ids": device_list,
                                "data-interval-min": interval_min,
                                "data-interval-sec": interval_sec,
                            },
                        )

        return self.async_show_form(
            step_id="user",
            data_schema=DATA_SCHEMA,
            errors=errors,
        )
