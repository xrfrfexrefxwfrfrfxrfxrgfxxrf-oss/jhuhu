#!/usr/bin/env python3
import subprocess
import os
import sys

def open_terminal():
    """
    Tries to open a terminal emulator by checking for common commands.
    """
    # A list of common terminal emulator commands, in order of preference.
    # You can add more to this list if needed.
    terminal_commands = [
        'gnome-terminal',  # GNOME
        'konsole',         # KDE
        'xfce4-terminal',  # XFCE
        'xterm',           # Fallback, very basic
        'mate-terminal',   # MATE
        'lxterminal',      # LXDE
    ]

    # Check which command is available in the system's PATH
    for cmd in terminal_commands:
        if os.system(f'which {cmd} > /dev/null 2>&1') == 0:
            try:
                print(f"Attempting to launch terminal using: {cmd}")
                # Use Popen to launch without blocking the Python script
                subprocess.Popen([cmd])
                print(f"Successfully launched {cmd}.")
                return True
            except Exception as e:
                print(f"Failed to launch {cmd}: {e}")
                continue

    print("Error: Could not find a supported terminal emulator.")
    print("Please install one of the following or add its command to the script:")
    print(terminal_commands)
    return False

if __name__ == "__main__":
    open_terminal()
