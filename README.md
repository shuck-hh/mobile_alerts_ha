# Mobile Alerts for Home Assistant

A Home Assistant custom component to use [Mobile Alerts](https://mobile-alerts.eu/) devices (Technoline/Technotrade).

## Currently supported sensor types

Currently, only temperature sensors with up to two temperatures are supported, but more is coming soon.

| Sensor type | Tested with these sensors: | Current support |
| ----------- | -------------------------- | --------------- |
| Type 3, 4 and 6 (Temperature) | MA10300 | 👍 Good, up to two Temperature values and a humidity value |
| Type 11 (Wind) | MA10660 | 👍Good, displaying WindSpeed (ws), WindGust (wg) and WindDirection (wd) |
| Type 8 (Rain) | MA10650 | 🟨 Usable, currently only displaying Temperature (t1) and Rain of the last 24h |

Every sensor also displays a low battery warning

## How to use

Currently, it's not published to the Marketplace's (former HACS) default list, so you need to add this repository to the Marketplace sources. It's not that hard though...

1. Go to the Marketplace (on HA version 2026.10.* or older, HACS if installed).
2. Click `Add from link` (may be called slightly different in HACS).
3. Paste the link to this repository into the text box: `https://github.com/shuck-hh/mobile_alerts_ha`.
4. Click `Add`.
5. Search for `Mobile Alerts for Home Assistant`.
6. Install the latest version.
7. Done!

The setup will guide you through the rest.

I'm planning to release this to HACS soon, so you won't have to add this repository manually.

## How it works

It uses the (undocumented) Mobile Alerts Phone API that is normally used to get the data to the phone app. For this I've created a [libary](/custom_components/mobile_alerts/lib/) using AI. It then converts the data into a dictionary and distributes it to the sensors in HA.

## Translations

Sensor and battery entity labels use Home Assistant's translations and follow
each user's selected interface language. The source strings are in
`custom_components/mobile_alerts/strings.json`, with language translations in
`custom_components/mobile_alerts/translations/`.

Device names come from the Mobile Alerts API and are not translated per
Home Assistant user. The integration currently requests those names in German.

## Special Thanks To

- [dehsgr](https://github.com/dehsgr) for his work on the repository [node-red-contrib-mobilealerts](https://github.com/dehsgr/node-red-contrib-mobilealerts), which I took inspiration from and
- [sarnau](https://github.com/sarnau) for his [reverse-engineering of the Mobile Alerts API](https://github.com/sarnau/MMMMobileAlerts/blob/master/MobileAlertsGatewayApplicationAPI.markdown)

>[!IMPORTANT]
>THIS IS NOT AN OFFICIAL MOBILE ALERTS SERVICE. IT IS NOT APPROVED BY OR ASSOCIATED WITH TECHNOTRADE OR DATA INFORMATION SERVICES GMBH.

>[!NOTE]
>Parts of this Project could contain AI-generated content, but 100% of the code was checked by me (a human).
