<img src="package/usr/share/pixmaps/macair-control.png" width="100" alt="MacAir Control fan">

# MacAir Control 5.3

[![Downloads of the 5.3 Debian package](https://img.shields.io/github/downloads/Fupper19/MacAir-Control/v5.3/MacAir-Control-5.3.deb?label=5.3%20downloads&color=168054)](https://github.com/Fupper19/MacAir-Control/releases/tag/v5.3) [![YouTube views and likes](docs/youtube.svg)](https://youtu.be/BHI_t6fdQI4) [![GitHub stars](https://img.shields.io/github/stars/Fupper19/MacAir-Control?style=flat&label=Stars&color=956300)](https://github.com/Fupper19/MacAir-Control/stargazers)

[**Download MacAir Control 5.3 (.deb)**](https://github.com/Fupper19/MacAir-Control/releases/download/v5.3/MacAir-Control-5.3.deb) · [Download ZIP](https://github.com/Fupper19/MacAir-Control/releases/download/v5.3/MacAir-Control-5.3.zip) · [Compatibility](#compatibility) · [Installation](#install-on-linux-mint-223)

A small GTK 3 desktop utility by Henrik Duus, developed with AI assistance for an Intel MacBook Air running Linux Mint. GPL-3.0-only. Independent community project.

[Dansk](docs/Dansk.md) · [Deutsch](docs/Deutsch.md) · [Release notes](docs/Release.md)

## Cooling on a 2020 MacBook Air

<img src="docs/macair-53.webp" width="360" alt="MacAir Control 5.3 beta 3 on Linux Mint showing 62 °C and 7,924 RPM with an 8,000 RPM target">

The project owner captured this 5.3 beta 3 screenshot during manual cooling on a 2020 Intel MacBook Air. It shows a single reading. Results depend on the machine and workload.

## Compatibility

| Environment | What to expect |
|---|---|
| Intel Air 2018 (8,1), 2019 (8,2), 2020 (9,1) | Experimental control with a single macsmc fan, positive plausible driver bounds, writable fan1_target and coretemp. Turbo requires intel_pstate/no_turbo. |
| Older Intel MacBook (1–7), Air (1–7), Pro (1–14) | Experimental MAX, Boost and thermal control with one or two compatible applesmc fans and coretemp. Simulated tests only. Fanless models cannot use fan control. |
| Apple Silicon Air | Monitoring only on an existing Linux installation with labeled CPU or SoC sensors. No fan or Intel Turbo controls. No promise of Linux support on any particular chip. |
| Other machines | Monitoring only where sensors are exposed. |

Model reference [Apple](https://support.apple.com/da-dk/102869). The graph uses the highest available matching reading. A missing reading is shown as unknown. Do not combine fan controllers.

**Hardware test · 5.1** — The project owner confirmed temperature readings, manual fan control, thermal control, Turbo Boost switching and the temperature graph on one Intel MacBook Air (2019, MacBookAir8,2). The 2018 and 2020 Intel profiles have simulated coverage for 5.1. Apple Silicon monitoring still needs hardware testing. Tray support depends on the desktop.

## Install on Linux Mint 22.3

Restore automatic cooling and quit older versions first. Download the .deb and [SHA256SUMS-5.3](https://github.com/Fupper19/MacAir-Control/releases/download/v5.3/SHA256SUMS-5.3) into the same folder and open a terminal there. The unsigned package contains Python scripts and uses the distribution's native GTK packages.

    sha256sum -c SHA256SUMS-5.3
    sudo apt install ./MacAir-Control-5.3.deb

For monitoring without installation, run `python3 -I package/usr/bin/macair-temperatur` from the source directory with GTK 3, PyGObject, GdkPixbuf and SVG support. This also works outside Debian packaging when those dependencies are present. Login startup is disabled in portable mode.

Launch MacAir Control from the menu without sudo. The old package name macair-temperatur is retained for upgrades. The app follows the desktop language. Try LANGUAGE=de macair-temperatur for German, da for Danish or en for English.

## Controls

* If the macsmc driver disables control, select **Enable fan control** and approve the prompt. This allows manual control until reboot. The green dot indicates readiness.
* **MAX** requests the maximum reported by each fan until stopped. **Boost** requests it for 5, 15 or 30 minutes and shows the remaining time. Use Restore Mac automatic control to stop early.

* The graph shows the hottest CPU reading over two minutes. RPM and target may differ. Target alone does not establish manual mode.
* Thermal control requests full speed at 85 °C and releases control at 75 °C. Select this mode again after opening the app. Login startup only opens the window.
* Slider control lasts up to five minutes. It rejects a lower initial setting than the current speed or target. At 80 °C it requests full speed for the rest of the session.
* Select Restore Mac automatic control before quitting. Closing the window also causes the helper to attempt restoration. Hiding to the tray leaves control active. Turbo is independent and can stay changed after closing.
* Use one controller at a time. Avoid suspend while controlling the fan. Hardware access prompts for administrator approval. Check actual RPM. If automatic control fails, retry and restart the computer. If the CPU stays near 100 °C at idle, shut down and have cooling checked.

Disable login startup, restore automatic cooling, undo any Turbo change and quit before removing with `sudo apt remove macair-temperatur`.

## Build and contribute

Run `sh build.sh` with Python 3.10+ and dpkg-deb on Linux. All source is under package. The build runs tests/check.py on fake sensor files. No system fan is touched by the tests. Report model identifier, distro, kernel, desktop, observed behavior and expected behavior. Remove serial numbers and personal details. Translations live in package/usr/lib/macair/i18n.json. Please include tests for hardware changes. Do not publish sensitive security reports as public issues.

## Updates since 5.2

The installed app checks the public GitHub releases API on startup and roughly every 24 hours while running. GitHub receives the request and your IP address. No sensor readings are sent. Disable daily checks under Updates or check manually at any time. Portable monitoring does not check for updates.

Only newer stable releases with the expected .deb and SHA256SUMS files are offered. Restore automatic fan control before downloading. After approval, the app verifies SHA-256, package name, architecture and version, then asks before closing and opening GDebi or the default desktop installer. Confirm installation there and reopen MacAir Control. Files are stored under the user cache directory in macair-control. The checksum detects corruption but is hosted alongside the unsigned package. It does not authenticate the publisher independently.

For maintainers, keep the vX.Y release tag, MacAir-Control-X.Y.deb, SHA256SUMS-X.Y, Debian version X.Y-1 and architecture all in sync with CURRENT in updates.py.
