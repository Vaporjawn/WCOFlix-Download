#!/usr/bin/env python3
"""
WCOFlix Video Downloader - Legacy Entry Point (Deprecated)

DEPRECATED: This file is maintained for backward compatibility only.
Please use: python main.py

Usage:
    python wcoflix_downloader.py

Then paste either:
- Series URL: https://www.wcoflix.tv/anime/squid-girl/season=all&lang=dub
- Episode URL: https://www.wcoflix.tv/squid-girl-episode-1-english-dubbed
"""

import sys

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("ERROR: Playwright is not installed.")
    print("Please install it with: pip install playwright")
    print("Then run: playwright install chromium")
    sys.exit(1)

# Import from the new modular structure
from wcoflix import WCOFlixDownloader


# Legacy compatibility - the class is now imported from wcoflix package
class WCOFlixDownloader(WCOFlixDownloader):
    """Legacy wrapper - inherits from the new modular implementation"""
    pass


def main():
    """Main entry point"""
    print("⚠️  DEPRECATION WARNING: wcoflix_downloader.py is deprecated")
    print("   Please use: python main.py")
    print("   Continuing with legacy entry point...\n")

    # You can set headless=True to run without visible browser window
    downloader = WCOFlixDownloader(headless=False)
    downloader.run_cli()


if __name__ == "__main__":
    main()
