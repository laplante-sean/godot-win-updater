# godot-win-updater

Small Windows utility to install or update Godot from an official release zip.

When a new Godot version drops, this script:

1. Extracts the zip (handling the extra top-level folder in Mono builds)
2. Removes the previous install in the target directory
3. Replaces the Start Menu shortcut (`Godot.lnk` or `Godot (mono).lnk`)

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

## Build a single-file exe

```powershell
uv run pyinstaller --onefile --name godot-win-updater main.py
```

The executable is written to `dist\godot-win-updater.exe`.
