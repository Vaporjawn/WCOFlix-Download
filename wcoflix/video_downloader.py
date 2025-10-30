"""
Video file downloading functionality
"""

import urllib.request
from pathlib import Path
from playwright.sync_api import Page

from .config import DOWNLOAD_DIR, DOWNLOAD_CHUNK_SIZE


def download_video(page: Page, video_url: str, title: str):
    """
    Download the video file

    Args:
        page: Playwright page object
        video_url: Direct URL to video file
        title: Title for the filename
    """
    download_path = DOWNLOAD_DIR / f"{title}.mp4"

    print("Initiating download...")

    # Try using urllib to download directly
    try:
        # Get cookies from the browser session
        cookies = page.context.cookies()
        cookie_str = '; '.join([f"{c['name']}={c['value']}" for c in cookies])

        # Create request with headers
        req = urllib.request.Request(
            video_url,
            headers={
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
                'Referer': page.url,
                'Cookie': cookie_str
            }
        )

        print("⏳ Downloading video (this may take a while)...")
        with urllib.request.urlopen(req) as response, open(download_path, 'wb') as out_file:
            # Download with progress indication
            total_size = int(response.headers.get('content-length', 0))
            downloaded = 0

            while True:
                chunk = response.read(DOWNLOAD_CHUNK_SIZE)
                if not chunk:
                    break
                out_file.write(chunk)
                downloaded += len(chunk)

                # Show progress
                if total_size > 0:
                    percent = (downloaded / total_size) * 100
                    mb_downloaded = downloaded / (1024 * 1024)
                    mb_total = total_size / (1024 * 1024)
                    print(f"\r  Progress: {percent:.1f}% ({mb_downloaded:.1f}MB / {mb_total:.1f}MB)", end='', flush=True)
                else:
                    mb_downloaded = downloaded / (1024 * 1024)
                    print(f"\r  Downloaded: {mb_downloaded:.1f}MB", end='', flush=True)

            print()  # New line after progress

        print(f"✓ Download complete: {download_path}")

    except Exception as e:
        print(f"\n❌ Download failed: {e}")
        print(f"💡 Video URL: {video_url}")
        print("   You can paste this URL in your browser or use a download manager")
