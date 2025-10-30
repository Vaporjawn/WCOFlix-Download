"""
Episode download orchestration
"""

from typing import Optional
from playwright.sync_api import Browser, TimeoutError as PlaywrightTimeout

from .config import (
    TIMEOUT_PAGE_LOAD,
    WAIT_PREMIUM_POPUP,
    WAIT_AFTER_POPUP_CLOSE,
    WAIT_MANUAL_DOWNLOAD,
    DOWNLOAD_DIR
)
from .url_utils import extract_title_from_url
from .popup_handler import close_popups, setup_popup_blocking
from .video_handler import interact_with_video, extract_video_url
from .video_downloader import download_video


def download_episode(browser: Browser, episode_url: str, episode_number: Optional[int] = None) -> bool:
    """
    Download a single episode

    Args:
        browser: Playwright browser instance
        episode_url: URL of the episode page
        episode_number: Optional episode number for progress display

    Returns:
        True if download successful, False otherwise
    """
    title = extract_title_from_url(episode_url)

    if episode_number:
        print(f"\n[Episode {episode_number}] {title}")
    else:
        print(f"\nDownloading: {title}")

    print(f"URL: {episode_url}")

    page = browser.new_page()

    # Set up popup and navigation blocking
    setup_popup_blocking(page)

    try:
        # Navigate to episode page
        print("Loading episode page...")
        page.goto(episode_url, wait_until="domcontentloaded", timeout=TIMEOUT_PAGE_LOAD)

        # Wait for page to load
        page.wait_for_timeout(3000)

        # Look for and close any initial popups/ads
        print("Checking for initial popups...")
        close_popups(page)

        # Wait the required 12 seconds
        print("Waiting 12 seconds before video becomes available...")
        for i in range(12, 0, -1):
            print(f"  ⏱️  {i} seconds remaining...", end='\r')
            page.wait_for_timeout(1000)
        print("  ✓ Wait complete!                    ")

        # CRITICAL: Close the premium popup that appears after 12 seconds
        print("Closing premium popup (Operation: Zero Delay)...")
        close_popups(page)
        page.wait_for_timeout(WAIT_AFTER_POPUP_CLOSE)

        # Try one more time to ensure popup is closed
        print("Double-checking for any remaining popups...")
        close_popups(page)
        page.wait_for_timeout(WAIT_AFTER_POPUP_CLOSE)

        # Debug: Take a screenshot to see current page state
        try:
            screenshot_path = "debug_after_popup_close.png"
            page.screenshot(path=screenshot_path)
            print(f"📸 Debug screenshot saved: {screenshot_path}")
        except Exception as e:
            print(f"  Could not save screenshot: {e}")

        # Try to find and click the play button
        print("Looking for video player...")
        video_found = interact_with_video(page)

        if not video_found:
            print("⚠️  Could not locate video player")
            print("💡 The page is open in the browser. You can:")
            print("   1. Manually click play and download the video")
            print("   2. The script will wait for 30 seconds")
            page.wait_for_timeout(30000)
            return False

        # Try to extract video source URL
        video_url = extract_video_url(page)

        if video_url:
            print(f"✓ Video URL found: {video_url}")
            print(f"💾 Downloading to: {DOWNLOAD_DIR / (title + '.mp4')}")

            # Download using the browser's download capability
            download_video(page, video_url, title)
            return True
        else:
            print("⚠️  Could not extract video URL automatically")
            print("💡 Manual download instructions:")
            print("   1. The video should be playing in the browser window")
            print("   2. RIGHT-CLICK on the video player")
            print("   3. Select 'Save video as...' from the menu")
            print(f"   4. Save to: {DOWNLOAD_DIR.absolute()}")
            print(f"   5. Filename: {title}.mp4")
            print("\n⏳ Waiting 60 seconds for you to download manually...")
            print("   (Press Ctrl+C to skip to next episode)")

            try:
                page.wait_for_timeout(WAIT_MANUAL_DOWNLOAD)
                # Assume manual download was successful
                return True
            except KeyboardInterrupt:
                print("\n⏭️  Skipped by user")
                return False

    except PlaywrightTimeout:
        print("⏱️  Timeout while loading page")
        return False
    except Exception as e:
        print(f"❌ Error downloading episode: {e}")
        return False
    finally:
        page.close()
