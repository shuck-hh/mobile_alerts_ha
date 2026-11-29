# mobile_alerts_ha
A Home Assistant custom component to use [Mobile Alerts](https://mobile-alerts.eu) devices (Technoline/Technotrade)

>[!NOTE]
>This was partially made made using AI, but 100% of the code was checked my me (a human)

## How to use
Currently, it's not published to the Marketplace (formely HACS) so you need to manually copy this to custom_components. It's not that hard though...
1. Open a file browser/ssh session/etc. on/to your Home Assistant server
2. Copy the content of this repository to `/custom_components/mobile_alerts`
3. Restart your Home Assistant Server
4. Go to the Devices and services Tab in settings
5. Click 'Add Integration'
6. Search for Mobile Alerts and select it.
The Setup will guide you through the rest.

I'm planning to release this to HACS soon

## Currently supported sensor types
- Temperature sensors
More coming soon

>[!IMPORTANT]
>THIS IS NOT AN OFFICIAL MOBILE ALERTS SERVICE. NOT APPROVED BY OR ASSOCIATED WITH TECHNOTRADE OR DATA INFORMATION SERVICES GMBH.


## Special Thanks To:
- [dehsgr](https://github.com/dehsgr) for his work on the repository [node-red-contrib-mobilealerts](https://github.com/dehsgr/node-red-contrib-mobilealerts) which I took inspiration of and
- [sarnau](https://github.com/sarnau) for his [reverse-engineering of the Mobile Alerts API](https://github.com/sarnau/MMMMobileAlerts/blob/master/MobileAlertsGatewayApplicationAPI.markdown)
