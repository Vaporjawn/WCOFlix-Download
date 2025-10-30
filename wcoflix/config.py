"""
Configuration constants for WCOFlix downloader
"""

from pathlib import Path

BASE_URL = "https://www.wcoflix.tv"
DOWNLOAD_DIR = Path("downloads")

# Browser configuration
BROWSER_ARGS = [
    '--disable-popup-blocking',  # We'll handle popups manually
]

# Timeout settings (in milliseconds)
TIMEOUT_PAGE_LOAD = 30000
TIMEOUT_ELEMENT_WAIT = 2000
TIMEOUT_POPUP_WAIT = 500
TIMEOUT_CLICK = 1000

# Wait durations
WAIT_DYNAMIC_CONTENT = 2000
WAIT_AFTER_POPUP_CLOSE = 1000
WAIT_PREMIUM_POPUP = 12000  # 12 seconds before video becomes available
WAIT_BETWEEN_CLICKS = 1000
WAIT_MANUAL_DOWNLOAD = 60000  # 60 seconds for manual download

# Download settings
DOWNLOAD_CHUNK_SIZE = 8192
