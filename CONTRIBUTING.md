# Contributing
Contributions of every size are welcome: bug reports, new sensor support, translations, documentation and code.
## Ways to contribute
- **Bug reports** – something does not work, crashes, or shows wrong values.
- **New sensor support** – you own a Mobile Alerts sensor that is not yet supported (or only partially supported) and can help add or test it.
- **Translations** – sensor and battery entity labels use Home Assistant's translation system. Source strings live in `custom_components/mobile_alerts/strings.json`, with per-language files in `custom_components/mobile_alerts/translations/`.
- **Documentation** – improvements to the README, setup instructions or this file.
- **Code** – refactoring, bug fixes, new features.
## Before you start
1. Search the [existing issues](https://github.com/shuck-hh/mobile_alerts_ha/issues) to avoid duplicates.
2. For larger changes (new sensor types, architectural changes), please open an issue first and describe your idea, so we can discuss the approach before you invest time.
3. Keep in mind that the Mobile Alerts API is undocumented and was reverse-engineered by others. Behaviour can change without notice, so changes to the data layer should be defensive (handle missing fields gracefully).
## Reporting a bug
Please include as much of the following as possible:
- Home Assistant version and how it is installed (OS, Container, …)
- Integration version (the commit or release you are running)
- The exact sensor model(s) affected (e.g. MA10300, MA10650, MA10660)
- Steps to reproduce the problem
- What you expected to happen and what actually happened
- Debug logs (see below), ideally from a restart of Home Assistant with the error present
### Enabling debug logging
Add this to your `configuration.yaml`, restart Home Assistant, reproduce the issue, and attach the relevant log excerpt (redact anything you consider private, such as device IDs):
```yaml
logger:
  default: warning
  logs:
    custom_components.mobile_alerts: debug
```
## Development setup
1. Fork the repository and clone your fork.
2. Copy (or symlink) the integration into your Home Assistant configuration directory:
   ```
   <config>/custom_components/mobile_alerts/
   ```
3. Restart Home Assistant.
4. Set up the integration via **Settings → Devices & Services → Add Integration** and search for "Mobile Alerts for Home Assistant".
5. After code changes, restart Home Assistant again to load them. Using `--skip-pip` speeds up restarts during development.
You need at least one Mobile Alerts gateway with real sensors to test meaningfully, since the integration polls the live Mobile Alerts API.
## Project structure
- `custom_components/mobile_alerts/` – the integration itself (config flow, coordinator, sensor platform, translations).
- `custom_components/mobile_alerts/strings.json` – source strings for entity labels and the config flow.
- `custom_components/mobile_alerts/translations/` – one JSON file per language.
## Adding a translation
1. Copy `custom_components/mobile_alerts/strings.json` to `custom_components/mobile_alerts/translations/<language code>.json` (e.g. `fr.json`).
2. Translate the values; keep keys and placeholders unchanged.
3. Open a pull request with a short note about which language you added.
Device names come from the Mobile Alerts API and are not translated per Home Assistant user, so there is nothing to translate there.
## Code guidelines
- Python, following the style already used in the codebase. Match the surrounding code before introducing new patterns.
- Keep changes focused: one logical change per pull request.
- New sensor support should follow the existing pattern for sensor types (each Mobile Alerts sensor type has its own data layout).
- Update `strings.json` and translations when you add or change user-facing strings.
## About AI-generated code
Parts of this project were made with AI assistance, but 100% of the code needs to be checked by a human. AI-assisted contributions are fine; what matters is that you understand every line you submit and can explain it. Pull requests with unreviewed, unexplained generated code will be asked to revise.
## Submitting a pull request
1. Create a branch for your change.
2. Make your change and test it against real hardware where possible.
3. Write a clear pull request description: what it fixes or adds, how you tested it, and which sensor models you verified it with.
4. Link any related issues (`Fixes #123`).
If your change affects a sensor type you do not own, say so plainly; it helps maintainers decide what still needs testing.
## Licensing
By contributing, you agree that your contributions are licensed under the MIT license of this repository.
## Questions?
Open an issue with the `question` label, or start a discussion if the repository has discussions enabled. There are no stupid questions; the maintainer built this with AI help and a lot of trial and error too.


>This file was made using AI.