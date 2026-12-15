#!/usr/bin/env python3

# ==========================================
# BROWSER SECURITY AUDIT - HOW TO USE
# ==========================================
#
# REQUIREMENT:
# Python 3 must be installed.
# No additional libraries required.
#
# WINDOWS (PowerShell)
# --------------------
# Download:
#
# Invoke-WebRequest https://raw.githubusercontent.com/Jaydaleywork/TryHackMe/main/scripts/browser-audit.py -OutFile browser-audit.py
#
# Run:
#
# python browser-audit.py
#
# LINUX / KALI / TRYHACKME ATTACKBOX
# ----------------------------------
# Download:
#
# wget https://raw.githubusercontent.com/Jaydaleywork/TryHackMe/main/scripts/browser-audit.py
#
# Run:
#
# python3 browser-audit.py
#
# GITHUB CODESPACES
# -----------------
# From your repository:
#
# python3 scripts/browser-audit.py
#
# HOW IT WORKS
# ------------
# 1. Run the script.
# 2. Confirm that you want to inspect the machine.
# 3. The operating system is detected automatically.
# 4. Supported browser profiles are located.
# 5. Saved-login storage is inspected.
# 6. Results appear in the terminal.
#
# WHAT ARE WE INVESTIGATING?
# --------------------------
# Browsers can store credentials locally.
#
# This script identifies where browser login
# information is stored and reports the
# protection mechanisms that may apply.
#
# It does not extract or decrypt passwords.
#
# Only run on authorised lab machines.
#
# ==========================================

import os
import sys
import platform
import sqlite3
from pathlib import Path


# ------------------------------------------
# DETECT OPERATING SYSTEM
# ------------------------------------------

def detect_os():
    return platform.system()


# ------------------------------------------
# FIND BROWSER LOCATIONS
# ------------------------------------------

def browser_locations():

    home = Path.home()
    system = detect_os()

    if system == "Windows":

        local = Path(
            os.environ.get(
                "LOCALAPPDATA",
                str(home / "AppData/Local")
            )
        )

        roaming = Path(
            os.environ.get(
                "APPDATA",
                str(home / "AppData/Roaming")
            )
        )

        return {
            "Chrome": ("chromium", local / "Google/Chrome/User Data"),
            "Edge": ("chromium", local / "Microsoft/Edge/User Data"),
            "Brave": ("chromium", local / "BraveSoftware/Brave-Browser/User Data"),
            "Chromium": ("chromium", local / "Chromium/User Data"),
            "Firefox": ("firefox", roaming / "Mozilla/Firefox/Profiles")
        }

    if system == "Darwin":

        support = home / "Library/Application Support"

        return {
            "Chrome": ("chromium", support / "Google/Chrome"),
            "Edge": ("chromium", support / "Microsoft Edge"),
            "Brave": ("chromium", support / "BraveSoftware/Brave-Browser"),
            "Chromium": ("chromium", support / "Chromium"),
            "Firefox": ("firefox", support / "Firefox/Profiles")
        }

    config = Path(
        os.environ.get(
            "XDG_CONFIG_HOME",
            str(home / ".config")
        )
    )

    return {
        "Chrome": ("chromium", config / "google-chrome"),
        "Edge": ("chromium", config / "microsoft-edge"),
        "Brave": ("chromium", config / "BraveSoftware/Brave-Browser"),
        "Chromium": ("chromium", config / "chromium"),
        "Firefox": ("firefox", home / ".mozilla/firefox")
    }


# ------------------------------------------
# IDENTIFY BROWSER PROFILES
# ------------------------------------------

def find_profiles(directory, browser_type):

    if not directory.is_dir():
        return []

    try:
        folders = [
            path for path in directory.iterdir()
            if path.is_dir()
        ]

    except OSError:
        return []

    if browser_type == "firefox":

        return [
            path for path in folders
            if (
                (path / "logins.json").is_file()
                or (path / "key4.db").is_file()
            )
        ]

    return [
        path for path in folders
        if (
            path.name == "Default"
            or path.name.startswith("Profile ")
        )
    ]


# ------------------------------------------
# COUNT CHROMIUM SAVED LOGINS
# ------------------------------------------

def count_logins(database):

    try:

        uri = database.resolve().as_uri() + "?mode=ro"

        connection = sqlite3.connect(
            uri,
            uri=True,
            timeout=2
        )

        try:
            result = connection.execute(
                "SELECT COUNT(*) FROM logins"
            ).fetchone()

            return result[0]

        finally:
            connection.close()

    except (sqlite3.Error, OSError, ValueError):
        return None


# ------------------------------------------
# IDENTIFY POSSIBLE PROTECTION
# ------------------------------------------

def identify_protection(browser_type):

    system = detect_os()

    if browser_type == "firefox":

        return (
            "Firefox NSS credential encryption. "
            "Primary Password configuration not determined."
        )

    if system == "Windows":

        return (
            "Chromium credential storage. "
            "Windows DPAPI or App-Bound Encryption "
            "may apply depending on browser version."
        )

    if system == "Darwin":

        return (
            "Chromium credential storage. "
            "macOS Keychain integration may apply."
        )

    return (
        "Chromium credential storage. "
        "Linux Secret Service, KWallet or another "
        "key-storage backend may apply."
    )


# ------------------------------------------
# MAIN PROGRAM
# ------------------------------------------

def main():

    print("\n==========================================")
    print("BROWSER SECURITY AUDIT")
    print("==========================================")

    print(f"\nOperating System: {detect_os()}")
    print(f"Current User Home: {Path.home()}")

    print("\nThis script inspects browser storage.")
    print("Passwords will not be extracted.")

    confirm = input(
        "\nInspect current-user browser profiles? (yes/no): "
    ).strip().lower()

    if confirm != "yes":
        raise SystemExit("Audit cancelled.")

    total_profiles = 0

    for browser, (browser_type, directory) in browser_locations().items():

        profiles = find_profiles(
            directory,
            browser_type
        )

        if not profiles:
            continue

        print("\n------------------------------------------")
        print(f"Browser: {browser}")
        print(f"Location: {directory}")
        print("------------------------------------------")

        for profile in profiles:

            total_profiles += 1

            print(f"\nProfile: {profile.name}")

            if browser_type == "firefox":

                login_file = profile / "logins.json"
                key_file = profile / "key4.db"

                print(
                    "Login Storage:",
                    "Found" if login_file.is_file() else "Not found"
                )

                print(
                    "NSS Key Database:",
                    "Found" if key_file.is_file() else "Not found"
                )

                print("Saved Login Count: Not inspected")

            else:

                database = profile / "Login Data"

                if database.is_file():

                    print("Credential Database: Found")
                    print("Database Format: SQLite")

                    count = count_logins(database)

                    if count is None:
                        print("Saved Login Count: Unavailable")
                    else:
                        print(f"Saved Login Count: {count}")

                else:

                    print("Credential Database: Not found")

            print("\nPossible Credential Protection:")
            print(identify_protection(browser_type))

    print("\n==========================================")
    print("AUDIT COMPLETE")
    print("==========================================")

    print(f"Profiles inspected: {total_profiles}")

    print(
        "\nProtection descriptions are indicative. "
        "The exact encryption mechanism was not verified."
    )

    print("No passwords were extracted or decrypted.")


if __name__ == "__main__":
    main()
