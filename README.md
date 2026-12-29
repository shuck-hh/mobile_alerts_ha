# Mobile Alerts for Home Assistant

[![Release](https://img.shields.io/github/v/release/shuck-hh/mobile_alerts_ha?include_prereleases)](https://github.com/shuck-hh/mobile_alerts_ha/releases)
[![hassfest](https://github.com/shuck-hh/mobile_alerts_ha/actions/workflows/hassfest.yaml/badge.svg)](https://github.com/shuck-hh/mobile_alerts_ha/actions/workflows/hassfest.yaml)
[![HACS Action](https://github.com/shuck-hh/mobile_alerts_ha/actions/workflows/validate_hacs.yaml/badge.svg)](https://github.com/shuck-hh/mobile_alerts_ha/actions/workflows/validate_hacs.yaml)
<!--[![Quality scale](https://img.shields.io/badge/quality_scale-bronze-CD7F32)](https://www.home-assistant.io/docs/quality_scale/)-->
[![Home Assistant](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fshuck-hh%2Fmobile_alerts_ha%2Fmain%2Fhacs.json&query=%24.homeassistant&label=Home%20Assistant&prefix=%E2%89%A5&color=blue)](https://www.home-assistant.io)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![HACS](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://github.com/hacs/integration)

A Home Assistant custom component to use [Mobile Alerts](https://mobile-alerts.eu/) devices (Technoline/Technotrade).

## Currently supported sensor types

| Sensor type | Tested with these sensors: | Current support |
| ----------- | -------------------------- | --------------- |
| Type 3, 4 and 6 (Temperature) | MA10300 | 👍 Good, up to two Temperature values and a humidity value |
| Type 11 (Wind) | MA10660 | 👍 Good, displaying WindSpeed (ws), WindGust (wg) and WindDirection (wd) |
| Type 8 (Rain) | MA10650 | 🟨 Usable, currently only displaying Temperature (t1) and Rain of the last 24h |

Every sensor also displays a low battery warning

## How to use

Currently, it's not published to the Marketplace's (former HACS) default list, so you need to add this repository to the Marketplace sources. It's not that hard though...

### Install via HACS/Marketplace

1. Go to the Marketplace (on HA version 2026.10.* or older, HACS if installed).
2. Search for `Mobile Alerts for Home Assistant`.
3. Install the latest version.
4. Done!

### Install manually

1. Go to the Marketplace (on HA version 2026.10.* or older, HACS if installed).
2. Click `Add from link` (may be called slightly different in HACS).
3. Paste the link to this repository into the text box: `https://github.com/shuck-hh/mobile_alerts_ha`.
4. Click `Add`.
5. Search for `Mobile Alerts for Home Assistant`.
6. Install the latest version.
7. Done!

The setup will guide you through the rest.

## How it works

It uses the (undocumented) Mobile Alerts Phone API that is normally used to get the data to the phone app. For this I've created a [libary](/custom_components/mobile_alerts/lib/) using AI. It then converts the data into a dictionary and distributes it to the sensors in HA.

## Translations

Sensor and battery entity labels use Home Assistant's translations and follow
each user's selected interface language. The source strings are in
`custom_components/mobile_alerts/strings.json`, with language translations in
`custom_components/mobile_alerts/translations/`.

Device names come from the Mobile Alerts API and are not translated per
Home Assistant user. The integration currently requests those names in German.

See [CONTRIBUTING.md](/CONTRIBUTING.md)

## Special Thanks To

- [dehsgr](https://github.com/dehsgr) for his work on the repository [node-red-contrib-mobilealerts](https://github.com/dehsgr/node-red-contrib-mobilealerts), which I took inspiration from and
- [sarnau](https://github.com/sarnau) for his [reverse-engineering of the Mobile Alerts API](https://github.com/sarnau/MMMMobileAlerts/blob/master/MobileAlertsGatewayApplicationAPI.markdown)

>[!IMPORTANT]
>THIS IS NOT AN OFFICIAL MOBILE ALERTS SERVICE. IT IS NOT APPROVED BY OR ASSOCIATED WITH TECHNOTRADE OR DATA INFORMATION SERVICES GMBH.

>[!NOTE]
>Parts of this Project could contain AI-generated content, but 100% of the code was checked by me (a human).
