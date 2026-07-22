"""
Script to automate the things I do literally every time a new version of Godot comes out

1. Extracts godot from the provided zip
2. Removes the old version in the install directory and puts the new one there
3. Removes the old start menu shortcut and adds a new one
"""
import os
import sys
import time
import shutil
import zipfile
import logging
import tempfile
import argparse
import traceback

from win32com.client import Dispatch

DEFAULT_INSTALL_PATH = os.path.join(os.path.expanduser("~"), "AppData", "Local", "Godot")
SHORTCUT_PATH = os.path.join(os.path.expanduser("~"), "AppData", "Roaming", "Microsoft", "Windows", "Start Menu", "Programs")


def setup_logging():
    """Setup logging."""
    logging.basicConfig(
        level=logging.INFO,
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler("godot-win-updater.log")
        ],
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def create_shortcut(target: str):
    """Create the shortcut."""
    print(f"Creating shortcut to: {target}")

    # Remove old shortcut
    for file in os.listdir(SHORTCUT_PATH):
        if file == "Godot.lnk":
            os.remove(os.path.join(SHORTCUT_PATH, file))
        if file == "Godot (mono).lnk":
            os.remove(os.path.join(SHORTCUT_PATH, file))

    lnk_name = "Godot.lnk"
    if "mono" in target:
        lnk_name = "Godot (mono).lnk"

    path = os.path.join(SHORTCUT_PATH, lnk_name)
    wDir = os.path.abspath(os.path.dirname(target))
    shell = Dispatch('WScript.Shell')
    shortcut = shell.CreateShortCut(path)
    shortcut.Targetpath = target
    shortcut.WorkingDirectory = wDir
    shortcut.IconLocation = target
    shortcut.save()


def main():
    """Entry Point."""
    parser = argparse.ArgumentParser(description="Update Godot")
    parser.add_argument("-p", "--install-path", help="Install directory for Godot", default=DEFAULT_INSTALL_PATH)
    parser.add_argument("godot", nargs=1)
    args = parser.parse_args()

    setup_logging()

    zpath = args.godot[0]
    if not zipfile.is_zipfile(zpath):
        parser.error(f"{zpath} is not a valid zip file.")

    is_mono = "mono" in zpath
    logging.info(f"Is mono: {is_mono}")

    # Make path if it doesn't exist
    if not os.path.isdir(args.install_path):
        os.makedirs(args.install_path, exist_ok=True)

    # Remove old versions
    for file in os.listdir(args.install_path):
        if file.startswith("Godot") and file.endswith(".exe") and not is_mono:
            logging.info(f"Removing old Godot: {file}")
            os.remove(os.path.join(args.install_path, file))
        if file == "GodotSharp" and os.path.isdir(os.path.join(args.install_path, file)) and is_mono:
            logging.info(f"Removing old GodotSharp: {file}")
            shutil.rmtree(os.path.join(args.install_path, file))

    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(zpath) as zf:
            zf.extractall(tmp)

        entries = os.listdir(tmp)

        if len(entries) == 1 and os.path.isdir(os.path.join(tmp, entries[0])):
            source = os.path.join(tmp, entries[0])
            logging.info(f"Using source: {source}")
        else:
            source = tmp
            logging.info(f"Using source: {source}")

        for name in os.listdir(source):
            logging.info(f"Moving {name} to {args.install_path}")
            shutil.move(os.path.join(source, name), os.path.join(args.install_path, name))

    godot_exe_path = None
    for file in os.listdir(args.install_path):
        if "console" in file:
            continue
        if file.endswith(".exe"):
            godot_exe_path = os.path.join(args.install_path, file)
            break

    create_shortcut(godot_exe_path)
    logging.info("Done.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        logging.error(f"Error: {exc}")
        traceback.print_exc()

    logging.info("This window will close in 5 seconds")
    time.sleep(5)
    sys.exit(0)
