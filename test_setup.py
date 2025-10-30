#!/usr/bin/env python3
"""
Test script to verify WCOFlix downloader setup
"""

import sys

def check_imports():
    """Check if all required packages are installed"""
    print("Checking dependencies...\n")

    errors = []

    # Check Playwright
    try:
        from playwright.sync_api import sync_playwright
        print("✓ Playwright installed")
    except ImportError:
        print("✗ Playwright NOT installed")
        errors.append("playwright")

    # Check BeautifulSoup
    try:
        from bs4 import BeautifulSoup
        print("✓ BeautifulSoup4 installed")
    except ImportError:
        print("✗ BeautifulSoup4 NOT installed")
        errors.append("beautifulsoup4")

    # Check lxml
    try:
        import lxml
        print("✓ lxml installed")
    except ImportError:
        print("✗ lxml NOT installed")
        errors.append("lxml")

    print()

    if errors:
        print("Missing packages:", ", ".join(errors))
        print("\nInstall with: pip3 install", " ".join(errors))
        return False
    else:
        print("✓ All dependencies installed!")
        return True

def check_playwright_browsers():
    """Check if Playwright browsers are installed"""
    print("\nChecking Playwright browsers...\n")

    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            try:
                browser = p.chromium.launch(headless=True)
                browser.close()
                print("✓ Chromium browser is installed and working")
                return True
            except Exception as e:
                print(f"✗ Chromium browser not installed or not working: {e}")
                print("\nInstall with: playwright install chromium")
                return False
    except Exception as e:
        print(f"✗ Error checking browsers: {e}")
        return False

def main():
    print("=" * 60)
    print("WCOFlix Downloader - Setup Test")
    print("=" * 60)
    print()

    deps_ok = check_imports()

    if deps_ok:
        browser_ok = check_playwright_browsers()
    else:
        browser_ok = False

    print()
    print("=" * 60)

    if deps_ok and browser_ok:
        print("✓ Everything is set up correctly!")
        print("\nYou can now run: python3 wcoflix_downloader.py")
    else:
        print("⚠ Setup incomplete")
        print("\nRun the setup script: ./setup.sh")
        print("Or install manually:")
        print("  pip3 install -r requirements.txt")
        print("  playwright install chromium")

    print("=" * 60)

if __name__ == "__main__":
    main()
