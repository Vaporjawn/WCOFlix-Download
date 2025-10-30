"""
Popup and advertisement handling
"""

from playwright.sync_api import Page

from .config import TIMEOUT_POPUP_WAIT, TIMEOUT_CLICK, WAIT_AFTER_POPUP_CLOSE


def close_popups(page: Page):
    """Attempt to close popups and ads"""
    print("Attempting to close popups...")

    close_attempts = 0

    # Strategy 1: Look for specific "Close" button text (case-insensitive)
    close_selectors = [
        'button:has-text("Close")',
        'button:has-text("close")',
        'button:has-text("CLOSE")',
        'a:has-text("Close")',
        'div:has-text("Close")',
        'button:has-text("×")',
        'button:has-text("✕")',
        'button:has-text("X")',
        '[aria-label*="close" i]',
        '.close',
        '#close',
        '.modal-close',
        '.popup-close',
        'button.btn-close',
        'button[class*="close"]',
        'div[class*="close"]',
        'a[class*="close"]',
    ]

    for selector in close_selectors:
        try:
            elements = page.locator(selector).all()
            for element in elements:
                try:
                    if element.is_visible(timeout=TIMEOUT_POPUP_WAIT):
                        element.click(timeout=TIMEOUT_CLICK)
                        close_attempts += 1
                        print(f"  ✓ Closed popup using selector: {selector}")
                        page.wait_for_timeout(WAIT_AFTER_POPUP_CLOSE // 2)
                except:
                    pass
        except:
            pass

    # Strategy 2: Look in iframes for close buttons
    try:
        for iframe in page.frames:
            try:
                iframe_close_selectors = [
                    'button:has-text("Close")',
                    'button:has-text("close")',
                    'a:has-text("Close")',
                ]
                for selector in iframe_close_selectors:
                    try:
                        elements = iframe.locator(selector).all()
                        for element in elements:
                            if element.is_visible(timeout=TIMEOUT_POPUP_WAIT):
                                element.click(timeout=TIMEOUT_CLICK)
                                close_attempts += 1
                                print(f"  ✓ Closed popup in iframe")
                                page.wait_for_timeout(WAIT_AFTER_POPUP_CLOSE // 2)
                    except:
                        pass
            except:
                pass
    except:
        pass

    # Strategy 3: Press Escape key (some popups respond to this)
    try:
        page.keyboard.press('Escape')
        page.wait_for_timeout(300)
    except:
        pass

    if close_attempts > 0:
        print(f"  ✓ Successfully closed {close_attempts} popup(s)")
    else:
        print("  ⚠ No popups found (or already closed)")


def setup_popup_blocking(page: Page):
    """
    Set up popup and navigation blocking

    Args:
        page: Playwright page instance
    """
    # Block popup windows
    def handle_popup(popup):
        print("  🚫 Blocked popup window")
        popup.close()

    page.on("popup", handle_popup)

    # Block navigation away from wcoflix
    def handle_navigation(route):
        url = route.request.url
        # Allow wcostream (video host) and wcoflix URLs
        if 'wcostream.com' in url or 'wcoflix.tv' in url:
            route.continue_()
        else:
            print(f"  🚫 Blocked navigation to: {url[:50]}...")
            route.abort()

    page.route('**/*', handle_navigation)
