"""
Main downloader class for backward compatibility
"""

from typing import List, Optional
from playwright.sync_api import Browser

from .browser import BrowserManager
from .url_utils import is_series_url, is_episode_url
from .episode_extractor import extract_episode_links
from .episode_downloader import download_episode
from .cli import run_cli


class WCOFlixDownloader:
    """Downloads videos from WCOFlix.tv - Legacy compatibility wrapper"""

    def __init__(self, headless: bool = False):
        """
        Initialize the downloader

        Args:
            headless: Run browser in headless mode (no visible window)
        """
        self.browser_manager = BrowserManager(headless=headless)

    def start_browser(self):
        """Start the browser instance"""
        self.browser_manager.start()

    def stop_browser(self):
        """Stop the browser instance"""
        self.browser_manager.stop()

    def is_series_url(self, url: str) -> bool:
        """Check if URL is a series page (contains /anime/)"""
        return is_series_url(url)

    def is_episode_url(self, url: str) -> bool:
        """Check if URL is an episode page"""
        return is_episode_url(url)

    def extract_episode_links(self, series_url: str) -> List[str]:
        """
        Extract all episode links from a series page

        Args:
            series_url: URL of the series page

        Returns:
            List of episode URLs
        """
        browser = self.browser_manager.get_browser()
        return extract_episode_links(browser, series_url)

    def download_episode(self, episode_url: str, episode_number: Optional[int] = None) -> bool:
        """
        Download a single episode

        Args:
            episode_url: URL of the episode page
            episode_number: Optional episode number for progress display

        Returns:
            True if download successful, False otherwise
        """
        browser = self.browser_manager.get_browser()
        return download_episode(browser, episode_url, episode_number)

    def run_cli(self):
        """Run the interactive CLI"""
        run_cli(headless=self.browser_manager.headless)
