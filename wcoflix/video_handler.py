"""
Video player interaction and video URL extraction
"""

from typing import Optional
from playwright.sync_api import Page

from .config import TIMEOUT_ELEMENT_WAIT, TIMEOUT_CLICK, WAIT_BETWEEN_CLICKS


def interact_with_video(page: Page) -> bool:
    """
    Try to interact with the video player with retries

    Args:
        page: Playwright page instance

    Returns:
        True if video player was found, False otherwise
    """
    video_found = False
    video_element = None
    target_iframe = None

    # Strategy 1: Look for video in iframes
    print("  Searching in iframes...")
    try:
        iframes = page.frames
        for i, iframe in enumerate(iframes):
            try:
                # Try to find video element in iframe
                video = iframe.locator('video').first
                if video.is_visible(timeout=TIMEOUT_ELEMENT_WAIT):
                    print(f"  ✓ Found video player in iframe #{i}")
                    video_found = True
                    video_element = video
                    target_iframe = iframe

                    # Multiple click attempts with delays for page loading
                    print("    Clicking video player multiple times...")
                    for attempt in range(3):
                        try:
                            video.click(timeout=TIMEOUT_CLICK)
                            print(f"      ✓ Click {attempt + 1}/3")
                            page.wait_for_timeout(WAIT_BETWEEN_CLICKS)
                        except:
                            pass

                    # Look for play button
                    _click_play_button(iframe, page)

                    # Try to trigger right-click save menu
                    print("    Attempting to trigger download...")
                    trigger_video_save(iframe, video, page)

                    return True
            except:
                continue
    except Exception as e:
        print(f"  Debug iframe search: {e}")

    # Strategy 2: Look for video in main page
    if not video_found:
        print("  Searching in main page...")
        try:
            video = page.locator('video').first
            if video.is_visible(timeout=TIMEOUT_ELEMENT_WAIT):
                print("  ✓ Found video player in main page")
                video_found = True
                video_element = video

                # Multiple click attempts
                print("    Clicking video player multiple times...")
                for attempt in range(3):
                    try:
                        video.click(timeout=TIMEOUT_CLICK)
                        print(f"      ✓ Click {attempt + 1}/3")
                        page.wait_for_timeout(WAIT_BETWEEN_CLICKS)
                    except:
                        pass

                # Look for play button
                _click_play_button(page, page)

                # Try to trigger right-click save menu
                print("    Attempting to trigger download...")
                trigger_video_save(page, video, page)

                return True
        except Exception as e:
            print(f"  Debug main page search: {e}")

    return video_found


def _click_play_button(frame, page: Page):
    """
    Try to click play button in the frame

    Args:
        frame: The frame or page containing the play button
        page: The main page object
    """
    play_selectors = [
        'button[aria-label*="play" i]',
        'button[class*="play"]',
        'div[class*="play"]',
        '.vjs-big-play-button',
        'button.play',
    ]

    for selector in play_selectors:
        try:
            play_btn = frame.locator(selector).first
            if play_btn.is_visible(timeout=TIMEOUT_CLICK // 2):
                play_btn.click(timeout=TIMEOUT_CLICK)
                print(f"    ✓ Clicked play button: {selector}")
                page.wait_for_timeout(WAIT_BETWEEN_CLICKS)
                break
        except:
            pass


def trigger_video_save(frame, video, page: Page):
    """
    Try to trigger video download via right-click menu or context menu

    Args:
        frame: The frame or page containing the video
        video: The video element locator
        page: The main page object
    """
    try:
        # Method 1: Try to get video URL and use JavaScript to download
        try:
            src = video.get_attribute('src', timeout=TIMEOUT_ELEMENT_WAIT)
            if src and src.startswith('http'):
                print(f"      ✓ Found video src: {src[:60]}...")
                # Use JavaScript to trigger download
                frame.evaluate(f"""
                    (src) => {{
                        const a = document.createElement('a');
                        a.href = src;
                        a.download = 'video.mp4';
                        document.body.appendChild(a);
                        a.click();
                        a.remove();
                    }}
                """, src)
                print("      ✓ Triggered JavaScript download")
                page.wait_for_timeout(2000)
                return
        except:
            pass

        # Method 2: Right-click on video element
        try:
            print("      Attempting right-click on video...")
            video.click(button='right', timeout=TIMEOUT_ELEMENT_WAIT)
            page.wait_for_timeout(WAIT_BETWEEN_CLICKS)

            # Try to press 'v' or 's' key for "Save video as" option
            page.keyboard.press('v')
            page.wait_for_timeout(500)
            print("      ✓ Right-clicked video element")
        except Exception as e:
            print(f"      Right-click attempt: {str(e)[:50]}")

    except Exception as e:
        print(f"      Download trigger failed: {str(e)[:50]}")


def extract_video_url(page: Page) -> Optional[str]:
    """
    Try to extract the direct video URL

    Args:
        page: Playwright page instance

    Returns:
        Video URL if found, None otherwise
    """
    # Method 1: Check video src attribute
    try:
        for iframe in page.frames:
            try:
                video = iframe.locator('video').first
                if video.is_visible():
                    src = video.get_attribute('src')
                    if src and src.startswith('http'):
                        return src
                    # Check source tags
                    sources = iframe.locator('video source').all()
                    for source in sources:
                        src = source.get_attribute('src')
                        if src and src.startswith('http'):
                            return src
            except:
                continue

        # Try main page
        video = page.locator('video').first
        if video.is_visible():
            src = video.get_attribute('src')
            if src and src.startswith('http'):
                return src
            # Check source tags
            sources = page.locator('video source').all()
            for source in sources:
                src = source.get_attribute('src')
                if src and src.startswith('http'):
                    return src
    except:
        pass

    return None
