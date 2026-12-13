<img src="package/usr/share/pixmaps/macair-control.png" width="100" alt="MacAir Control fan">

# MacAir Control 5.0 preview

[![Downloads of the 5.0 preview Debian package](https://img.shields.io/github/downloads/Fupper19/MacAir-Control/v5.0-preview/MacAir-Control-5.deb?label=Downloads&color=168054)](https://github.com/Fupper19/MacAir-Control/releases/tag/v5.0-preview) [![YouTube views and likes](docs/youtube.svg)](https://youtu.be/BHI_t6fdQI4) [![GitHub stars](https://img.shields.io/github/stars/Fupper19/MacAir-Control?style=flat&label=Stars&color=956300)](https://github.com/Fupper19/MacAir-Control/stargazers)

[**Download MacAir Control 5.0 (.deb)**](https://github.com/Fupper19/MacAir-Control/releases/download/v5.0-preview/MacAir-Control-5.deb) · [Compatibility](#compatibility) · [Installation](#install-on-linux-mint-223)

A small GTK 3 desktop utility by Henrik Duus, developed with AI assistance for an Intel MacBook Air running Linux Mint. GPL-3.0-only. Independent community project.

[Dansk](docs/Dansk.md) · [Deutsch](docs/Deutsch.md) · [Release notes](docs/Release.md)

## Compatibility

| Environment | What to expect |
|---|---|
| MacBookAir9,1, Intel, T2 Linux, macsmc, one fan reporting 2700–8000 RPM | Fan control requires a writable fan1_target and coretemp readings. Turbo control requires intel_pstate/no_turbo. |
| Other amd64 Linux machines | Read-only monitoring where coretemp or macsmc readings exist. No control. |
| Apple Silicon | Unsupported. |

Henrik reported success with 4.0 on Linux Mint 22.3 Cinnamon. Version 5 is a preview tested with simulated readings. The graphical interface and controls need hardware testing. Tray support depends on the desktop.

## Install on Linux Mint 22.3

Restore automatic cooling and quit older versions first. Download [MacAir-Control-5.deb](https://github.com/Fupper19/MacAir-Control/releases/download/v5.0-preview/MacAir-Control-5.deb) and [SHA256SUMS](https://github.com/Fupper19/MacAir-Control/releases/download/v5.0-preview/SHA256SUMS). The preview package is unsigned. Open a terminal in the download folder.

    sha256sum -c SHA256SUMS
    sudo apt install ./MacAir-Control-5.deb

Launch MacAir Control from the menu without sudo. The old package name macair-temperatur is retained for upgrades. The app follows the desktop language. Try LANGUAGE=de macair-temperatur for German, da for Danish or en for English.

## Controls

* The graph shows the hottest CPU reading over two minutes. RPM and target may differ. Target alone does not establish manual mode.
* Thermal control requests full speed at 85 °C and releases control at 75 °C. Select this mode again after opening the app. Login startup only opens the window.
* Manual control lasts up to five minutes. It rejects a lower initial setting than the current speed or target. At 80 °C it requests full speed for the rest of the session.
* Select Restore Mac automatic control before quitting. Closing the window also causes the helper to attempt restoration. Hiding to the tray leaves control active. Turbo is independent and can stay changed after closing.
* Use one controller at a time. Avoid suspend while controlling the fan. Hardware access prompts for administrator approval. Check actual RPM. If automatic control fails, retry and restart the computer. If the CPU stays near 100 °C at idle, shut down and have cooling checked.

Disable login startup, restore automatic cooling, undo any Turbo change and quit before removing with `sudo apt remove macair-temperatur`.

## Build and contribute

Run `sh build.sh` with Python 3.10+ and dpkg-deb on Linux. All source is under package. The build runs tests/check.py on fake sensor files. No system fan is touched by the tests. Report model identifier, distro, kernel, desktop, observed behavior and expected behavior. Remove serial numbers and personal details. Translations live in package/usr/lib/macair/i18n.json. Please include tests for hardware changes. Do not publish sensitive security reports as public issues.
