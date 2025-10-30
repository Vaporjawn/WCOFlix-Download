# Quick Start Guide

## First Time Setup (5 minutes)

1. **Run the setup script:**
   ```bash
   ./setup.sh
   ```

   Or manually:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   playwright install chromium
   ```

2. **Start the downloader:**
   ```bash
   ./run.sh
   ```

   Or manually:
   ```bash
   source venv/bin/activate
   python wcoflix_downloader.py
   ```## Usage Examples

### Download an Entire Series

1. Run the script: `python3 wcoflix_downloader.py`
2. Paste series URL: `https://www.wcoflix.tv/anime/squid-girl/season=all&lang=dub`
3. Type `y` when asked to confirm
4. Wait for all episodes to download

### Download a Single Episode

1. Run the script: `python3 wcoflix_downloader.py`
2. Paste episode URL: `https://www.wcoflix.tv/squid-girl-episode-1-english-dubbed`
3. Wait for download to complete

### Exit the Script

Type `quit` or `exit` or press `Ctrl+C`

## Where are my downloads?

All videos are saved in the `downloads/` folder in this directory.

## Tips

- **Visible Browser**: The browser window will open so you can see what's happening
- **12-Second Wait**: The script automatically waits 12 seconds on each episode page (site requirement)
- **Popup Handling**: The script tries to close popups automatically
- **Manual Fallback**: If automatic download fails, you can manually right-click and save the video

## Common Issues

**Script won't start:**
```bash
# Install dependencies
pip3 install -r requirements.txt
playwright install chromium
```

**Browser won't open:**
```bash
# Reinstall Playwright browsers
playwright install --force chromium
```

**Videos won't download:**
- Check your internet connection
- Make sure you have enough disk space
- Try downloading a single episode first to test
- The script will display the video URL if automatic download fails

## Need Help?

Check the full README.md for detailed troubleshooting and configuration options.
