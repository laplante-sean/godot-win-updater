# godot-win-updater

Small Windows utility to install or update Godot from an official release zip.

When a new Godot version drops, this script:

1. Extracts the zip (handling the extra top-level folder in Mono builds)
2. Removes the previous install in the target directory
3. Replaces the Start Menu shortcut (`Godot.lnk` or `Godot (mono).lnk`)
4. Attempts to pin Godot to the Start menu pinned section (best-effort; Windows may ignore this)

## Requirements

- Windows
- Python 3.12+ (for running from source)
- uv (for dependencies/building)

## Setup

```powershell
uv sync
```

## Usage

Pass the path to a Godot Windows zip as the only positional argument (or drag and drop the `.zip` on the `.py` file):

```powershell
uv run python main.py C:\Downloads\Godot_v4.5-stable_win64.exe.zip
```

Mono builds work the same way — the zip filename just needs `mono` in it so the script knows to clean up `GodotSharp`:

```powershell
uv run python main.py C:\Downloads\Godot_v4.5-stable_mono_win64.zip
```

Optional custom install directory (default is `%LOCALAPPDATA%\Godot`):

```powershell
uv run python main.py -p D:\Tools\Godot C:\Downloads\Godot_v4.5-stable_win64.exe.zip
```

After building the exe (below), you can drag a zip onto `godot-win-updater.exe` instead of passing the path on the command line.

Logs are written to `godot-win-updater.log` in the current working directory.

### Pin to Start

The script tries to pin Godot using the same undocumented shell verbs Windows exposes for "Pin to Start" (`startpin` / `pintostartscreen`). Microsoft does not provide a supported API for this on consumer Windows, so it may silently fail on some versions (especially Windows 11) or for apps outside `Program Files`. If pinning does not work, the Programs shortcut is still created — pin manually once from Start search or the shortcut's context menu.

## Build a single-file exe

```powershell
uv run pyinstaller --onefile --name godot-win-updater main.py
```

The executable is written to `dist\godot-win-updater.exe`.
