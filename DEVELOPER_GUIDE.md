# Quick Developer Reference

## Module Import Guide

### Configuration
```python
from wcoflix.config import (
    BASE_URL,
    DOWNLOAD_DIR,
    TIMEOUT_PAGE_LOAD,
    WAIT_PREMIUM_POPUP,
    BROWSER_ARGS
)
```

### Browser Management
```python
from wcoflix.browser import BrowserManager

# Usage
browser_mgr = BrowserManager()
browser_mgr.start()
browser = browser_mgr.get_browser()
# ... do work ...
browser_mgr.stop()
```

### URL Utilities
```python
from wcoflix.url_utils import (
    is_series_url,
    is_episode_url,
    sanitize_filename,
    extract_title_from_url
)

# Examples
if is_series_url(url):
    print("This is a series page")

if is_episode_url(url):
    print("This is an episode page")

clean_name = sanitize_filename("My Video: Episode 1")
# Result: "My_Video_Episode_1"

title = extract_title_from_url("https://wcoflix.tv/cowboy-bebop-episode-1")
# Result: "cowboy-bebop-episode-1"
```

### Episode Extraction
```python
from wcoflix.episode_extractor import extract_episode_links

# Usage
episode_urls = extract_episode_links(browser, series_url)
# Returns: List[str] of episode URLs
```

### Popup Handling
```python
from wcoflix.popup_handler import close_popups, setup_popup_blocking

# Close existing popups
close_popups(page)

# Setup blocking for future popups
await setup_popup_blocking(page)
```

### Video Handling
```python
from wcoflix.video_handler import (
    interact_with_video,
    extract_video_url,
    trigger_video_save
)

# Interact with video player (3-click strategy)
interact_with_video(page)

# Extract video source URL
video_url = extract_video_url(page)

# Trigger automated download
trigger_video_save(page, "output.mp4")
```

### Video Downloading
```python
from wcoflix.video_downloader import download_video

# Download video file
success = download_video(
    browser,
    video_url="https://example.com/video.mp4",
    filename="episode1.mp4"
)
```

### Episode Orchestration
```python
from wcoflix.episode_downloader import download_episode

# Complete episode download workflow
success = download_episode(
    browser,
    episode_url="https://wcoflix.tv/cowboy-bebop-episode-1"
)
```

### CLI Interface
```python
from wcoflix.cli import run_cli

# Run interactive CLI
run_cli(browser_manager)
```

### Complete Example
```python
from wcoflix import WCOFlixDownloader

# Simple usage (recommended)
downloader = WCOFlixDownloader()
downloader.run_cli()
```

## Common Patterns

### Pattern 1: Download Single Episode
```python
from wcoflix.browser import BrowserManager
from wcoflix.episode_downloader import download_episode

browser_mgr = BrowserManager()
try:
    browser_mgr.start()
    browser = browser_mgr.get_browser()

    success = download_episode(
        browser,
        "https://wcoflix.tv/cowboy-bebop-episode-1"
    )

    if success:
        print("Download complete!")
finally:
    browser_mgr.stop()
```

### Pattern 2: Batch Download Series
```python
from wcoflix.browser import BrowserManager
from wcoflix.episode_extractor import extract_episode_links
from wcoflix.episode_downloader import download_episode

browser_mgr = BrowserManager()
try:
    browser_mgr.start()
    browser = browser_mgr.get_browser()

    # Extract all episodes
    series_url = "https://wcoflix.tv/anime/cowboy-bebop"
    episodes = extract_episode_links(browser, series_url)

    # Download each episode
    for episode_url in episodes:
        success = download_episode(browser, episode_url)
        if not success:
            break  # Fail-fast

finally:
    browser_mgr.stop()
```

### Pattern 3: Custom Popup Handling
```python
from wcoflix.popup_handler import close_popups, setup_popup_blocking

async def custom_download(page):
    # Setup blocking first
    await setup_popup_blocking(page)

    # Navigate
    await page.goto(url)

    # Close any popups that got through
    close_popups(page)

    # Continue with your logic...
```

### Pattern 4: Video URL Extraction Only
```python
from wcoflix.video_handler import interact_with_video, extract_video_url

# Just get the video URL without downloading
interact_with_video(page)
video_url = extract_video_url(page)
print(f"Video URL: {video_url}")
```

## Module Dependencies

```
User Code
  ↓
wcoflix.WCOFlixDownloader (downloader.py)
  ↓
wcoflix.cli.run_cli (cli.py)
  ↓
  ├─→ wcoflix.browser.BrowserManager
  ├─→ wcoflix.url_utils (is_series_url, is_episode_url)
  ├─→ wcoflix.episode_extractor.extract_episode_links
  └─→ wcoflix.episode_downloader.download_episode
        ↓
        ├─→ wcoflix.url_utils.extract_title_from_url
        ├─→ wcoflix.popup_handler (close_popups, setup_popup_blocking)
        ├─→ wcoflix.video_handler (interact_with_video, extract_video_url)
        └─→ wcoflix.video_downloader.download_video
```

## Error Handling

### Pattern: Try-Except with Cleanup
```python
from wcoflix.browser import BrowserManager

browser_mgr = BrowserManager()
try:
    browser_mgr.start()
    browser = browser_mgr.get_browser()

    # Your download logic here

except Exception as e:
    print(f"Error: {e}")
finally:
    # Always cleanup
    browser_mgr.stop()
```

### Pattern: Graceful Degradation
```python
from wcoflix.video_handler import extract_video_url

try:
    video_url = extract_video_url(page, timeout=15000)
except Exception:
    print("Automated extraction failed. Manual download required.")
    input("Press Enter after manually saving the video...")
```

## Configuration Customization

### Option 1: Modify config.py
```python
# wcoflix/config.py
DOWNLOAD_DIR = "my_custom_downloads"
TIMEOUT_PAGE_LOAD = 60000  # Increase for slow connections
```

### Option 2: Override at Runtime
```python
import wcoflix.config as config
config.DOWNLOAD_DIR = "custom_downloads"
```

## Testing Individual Modules

### Test browser.py
```python
from wcoflix.browser import BrowserManager

mgr = BrowserManager()
mgr.start()
browser = mgr.get_browser()
print(f"Browser started: {browser is not None}")
mgr.stop()
```

### Test url_utils.py
```python
from wcoflix.url_utils import is_series_url, sanitize_filename

assert is_series_url("https://wcoflix.tv/anime/cowboy-bebop")
assert not is_series_url("https://wcoflix.tv/cowboy-bebop-episode-1")

filename = sanitize_filename("Test: Video #1")
assert filename == "Test_Video_1"
```

### Test popup_handler.py
```python
from wcoflix.popup_handler import close_popups

# Requires a page object
page = browser.new_page()
page.goto("https://wcoflix.tv/...")
close_popups(page)  # Should remove all popups
```

## Debugging Tips

### Enable Verbose Logging
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Disable Headless Mode (see browser)
```python
# In wcoflix/config.py
BROWSER_ARGS = [
    # Remove or comment out "--headless=new"
    "--disable-blink-features=AutomationControlled",
    # ... other args
]
```

### Add Print Statements
```python
# Example in video_handler.py
def extract_video_url(page, timeout=15000):
    print(f"DEBUG: Waiting for video element...")
    video = page.wait_for_selector("video", timeout=timeout)
    src = video.get_attribute("src")
    print(f"DEBUG: Found video URL: {src}")
    return src
```

### Check Page State
```python
# Take screenshot for debugging
page.screenshot(path="debug.png")

# Print page HTML
print(page.content())

# Check console messages
page.on("console", lambda msg: print(f"CONSOLE: {msg.text}"))
```

## Performance Tips

### Reuse Browser Instance
```python
# Good: Reuse browser for multiple downloads
browser_mgr = BrowserManager()
browser_mgr.start()
browser = browser_mgr.get_browser()

for url in episode_urls:
    download_episode(browser, url)

browser_mgr.stop()

# Bad: Start/stop browser for each download (slow!)
for url in episode_urls:
    mgr = BrowserManager()
    mgr.start()
    download_episode(mgr.get_browser(), url)
    mgr.stop()  # Very slow!
```

### Parallel Downloads (Advanced)
```python
import asyncio
from concurrent.futures import ThreadPoolExecutor

def download_worker(episode_url):
    # Each worker gets its own browser
    mgr = BrowserManager()
    try:
        mgr.start()
        download_episode(mgr.get_browser(), episode_url)
    finally:
        mgr.stop()

# Download 3 episodes in parallel
with ThreadPoolExecutor(max_workers=3) as executor:
    executor.map(download_worker, episode_urls)
```

## Common Issues

### Issue: Import Error
```python
ModuleNotFoundError: No module named 'wcoflix'
```
**Solution**: Activate virtual environment
```bash
source venv/bin/activate
```

### Issue: Browser Doesn't Start
```python
playwright._impl._errors.Error: Executable doesn't exist
```
**Solution**: Install Playwright browsers
```bash
playwright install chromium
```

### Issue: Download Directory Not Found
**Solution**: Create it in config.py or manually
```python
import os
os.makedirs("downloads", exist_ok=True)
```

### Issue: Timeout Errors
**Solution**: Increase timeouts in config.py
```python
TIMEOUT_PAGE_LOAD = 60000  # 60 seconds
WAIT_PREMIUM_POPUP = 20000  # 20 seconds
```

## Quick Reference Card

| Task | Module | Function |
|------|--------|----------|
| Start browser | `browser` | `BrowserManager().start()` |
| Check URL type | `url_utils` | `is_series_url()` / `is_episode_url()` |
| Get episodes | `episode_extractor` | `extract_episode_links()` |
| Close popups | `popup_handler` | `close_popups()` |
| Get video URL | `video_handler` | `extract_video_url()` |
| Download file | `video_downloader` | `download_video()` |
| Download episode | `episode_downloader` | `download_episode()` |
| Run CLI | `cli` | `run_cli()` |
| All-in-one | `WCOFlixDownloader` | `run_cli()` |
