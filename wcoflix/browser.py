"""
Browser management functionality
"""

import sys
from typing import Optional
from playwright.sync_api import sync_playwright, Browser

from .config import BROWSER_ARGS, DOWNLOAD_DIR


class BrowserManager:
    """Manages browser instance lifecycle"""

    def __init__(self, headless: bool = False):
        """
        Initialize browser manager

        Args:
            headless: Run browser in headless mode (no visible window)
        """
        self.headless = headless
        self.browser: Optional[Browser] = None
        self.playwright = None

    def start(self):
        """Start the browser instance"""
        print("Starting browser...")
        DOWNLOAD_DIR.mkdir(exist_ok=True)
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=self.headless,
            downloads_path=str(DOWNLOAD_DIR.absolute()),
            args=BROWSER_ARGS
        )

    def stop(self):
        """Stop the browser instance"""
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()

    def get_browser(self) -> Browser:
        """Get the browser instance"""
        if not self.browser:
            raise RuntimeError("Browser not started. Call start() first.")
        return self.browser
