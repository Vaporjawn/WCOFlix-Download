#!/usr/bin/env python3
"""
WCOFlix Video Downloader - Main Entry Point
Downloads anime episodes from wcoflix.tv

Usage:
    python main.py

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

from wcoflix import WCOFlixDownloader


def main():
    """Main entry point"""
    # You can set headless=True to run without visible browser window
    downloader = WCOFlixDownloader(headless=False)
    downloader.run_cli()


if __name__ == "__main__":
    main()
