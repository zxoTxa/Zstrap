<div align="center">
  <img alt="Zstrap" src="Images/zxoos_logo.png" width="120">
</div>

# Zstrap

Roblox launcher for Windows with live FastFlag injection and an in-game overlay.

![Zstrap](Images/screenshot.png)

## Install

Download `Zstrap-Setup-3.0.exe` from [Releases](../../releases) and run it.

Installs for the current user in `%LOCALAPPDATA%\Programs\Zstrap` with a desktop shortcut. Windows 10/11 64-bit.

## Features

- Opens `roblox://` and `roblox-player:` links from your browser
- Live FastFlag injection, no `ClientAppSettings.json`
- Presets: Max FPS & Low Latency, HD Graphics, Desync
- Overlay with inject, auto-inject and spoof
- Offsets dumped from the running client and refreshed automatically

## Source

Source is public under the MIT license. `Zstrap-3.0-Source.zip` is attached to the release.

```
pip install -r requirements.txt
python Zstrap.py
```

Installers are built with Inno Setup 6: `iscc installer\Zstrap.iss`

## License

MIT. See [LICENSE](LICENSE).
