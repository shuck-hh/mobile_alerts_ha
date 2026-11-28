import voluptuous as vol
from homeassistant import config_entries

import gettext

language = gettext.translation("messages", localedir="locales", languages=["de-DE", "en"], fallback=True)
language.install()

DOMAIN = "mobile_alerts"

DATA_SCHEMA = vol.Schema({
    vol.Required("phone_id"): str,
    vol.Required("device_ids"): str,
})

class MobileAlertsConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Config Flow für Mobile Alerts."""
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}

        if user_input is not None:
            # Kommagetrennten String in eine saubere Liste umwandeln
            raw_ids = user_input["device_ids"]
            device_list = [d.strip().upper() for d in raw_ids.split(",") if d.strip()]

            if not device_list:
                errors["device_ids"] = "invalid_device_ids"
            else:
                return self.async_create_entry(
                    title=f"Mobile Alerts ({user_input['phone_id']})",
                    data={
                        "phone_id": user_input["phone_id"].strip(),
                        "device_ids": device_list,
                    },
                )

        return self.async_show_form(
            step_id="user",
            data_schema=DATA_SCHEMA,
            errors=errors,
        )
