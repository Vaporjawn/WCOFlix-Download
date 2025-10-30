# WCOFlix Downloader - Project Overview

## 📁 Project Structure

```
WCOFlix-Download/
├── wcoflix_downloader.py   # Main download script
├── requirements.txt         # Python dependencies
├── setup.sh                 # Automated setup script
├── test_setup.py            # Setup verification script
├── README.md                # Full documentation
├── QUICKSTART.md            # Quick start guide
├── .gitignore               # Git ignore rules
└── downloads/               # Downloaded videos (created on first run)
```

## 🚀 Getting Started (30 seconds)

### Option 1: Automated Setup
```bash
./setup.sh
./run.sh
```

### Option 2: Manual Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
playwright install chromium
python wcoflix_downloader.py
```

### Option 3: Test Your Setup First
```bash
python3 test_setup.py
```

## 📺 How to Use

### Download a Full Series
1. Run: `python3 wcoflix_downloader.py`
2. Paste: `https://www.wcoflix.tv/anime/squid-girl/season=all&lang=dub`
3. Confirm: `y`
4. Wait for downloads to complete

### Download Single Episode
1. Run: `python3 wcoflix_downloader.py`
2. Paste: `https://www.wcoflix.tv/squid-girl-episode-1-english-dubbed`
3. Wait for download to complete

## 🎯 Key Features

- ✅ **Smart URL Detection**: Automatically detects series vs episode URLs
- ✅ **Batch Downloads**: Download entire seasons with one command
- ✅ **Auto Popup Handling**: Closes ads and popups automatically
- ✅ **12-Second Wait**: Respects site's required wait time
- ✅ **Browser Automation**: Uses Playwright for reliable interaction
- ✅ **Progress Tracking**: Shows download progress for each episode
- ✅ **Manual Fallback**: Provides video URL if auto-download fails
- ✅ **Organized Storage**: Saves all videos in dedicated `downloads/` folder

## 🛠️ Technical Details

### Dependencies
- **Playwright**: Browser automation (handles JavaScript, popups, dynamic content)
- **BeautifulSoup4**: HTML parsing (extracts episode links)
- **lxml**: Fast HTML/XML processing

### How It Works
1. **URL Analysis**: Determines if input is series or episode URL
2. **Episode Extraction**: For series URLs, scrapes all episode links
3. **Browser Launch**: Opens automated Chrome browser
4. **Page Navigation**: Loads each episode page
5. **Popup Handling**: Closes ads and popups automatically
6. **Wait Period**: Waits required 12 seconds
7. **Video Detection**: Finds video player in page or iframes
8. **URL Extraction**: Gets direct video source URL
9. **Download**: Initiates download to `downloads/` folder

### Supported URL Formats

**Series URLs** (downloads all episodes):
- `https://www.wcoflix.tv/anime/{name}/season=all&lang=dub`
- `https://www.wcoflix.tv/anime/{name}/season=all&lang=sub`
- `https://www.wcoflix.tv/anime/{name}`

**Episode URLs** (downloads single episode):
- `https://www.wcoflix.tv/{name}-episode-{number}-english-dubbed`
- `https://www.wcoflix.tv/{name}-season-{s}-episode-{e}-english-dubbed`
- `https://www.wcoflix.tv/{name}-ova-episode-{number}-english-dubbed`

## 🔧 Configuration Options

Edit `wcoflix_downloader.py` to customize:

```python
# Run browser in background (no visible window)
downloader = WCOFlixDownloader(headless=True)

# Change download folder
DOWNLOAD_DIR = Path("my_videos")
```

## 📝 File Descriptions

### wcoflix_downloader.py
Main Python script containing:
- `WCOFlixDownloader` class: Core downloader logic
- CLI interface for user interaction
- Browser automation with Playwright
- Episode link extraction with BeautifulSoup
- Video URL detection and download

### setup.sh
Bash script that:
- Checks Python installation
- Installs Python dependencies
- Installs Playwright browsers
- Creates downloads directory
- Confirms successful setup

### test_setup.py
Verification script that:
- Checks if dependencies are installed
- Verifies Playwright browser installation
- Tests browser launch capability
- Provides setup instructions if needed

### requirements.txt
Python package dependencies:
- playwright>=1.40.0
- beautifulsoup4>=4.12.0
- lxml>=4.9.0

## 🎓 Usage Examples

### Example 1: Full Series Download
```bash
$ python3 wcoflix_downloader.py

Paste URL: https://www.wcoflix.tv/anime/squid-girl/season=all&lang=dub

Fetching episode list from: https://www.wcoflix.tv/anime/squid-girl/season=all&lang=dub
Found 27 episodes
Download all episodes? (y/n): y

[Episode 1] Squid Girl Episode 1 English Dubbed
URL: https://www.wcoflix.tv/squid-girl-episode-1-english-dubbed
Loading episode page...
Waiting 12 seconds before video becomes available...
✓ Found video player
✓ Video URL found: https://...
💾 Downloading to: downloads/Squid Girl Episode 1 English Dubbed.mp4
...
```

### Example 2: Single Episode Download
```bash
$ python3 wcoflix_downloader.py

Paste URL: https://www.wcoflix.tv/squid-girl-episode-1-english-dubbed

Downloading: Squid Girl Episode 1 English Dubbed
URL: https://www.wcoflix.tv/squid-girl-episode-1-english-dubbed
Loading episode page...
Waiting 12 seconds before video becomes available...
✓ Found video player
✓ Video URL found: https://...
💾 Downloading to: downloads/Squid Girl Episode 1 English Dubbed.mp4
```

## 🐛 Troubleshooting

### Script won't run
```bash
# Install dependencies
pip3 install -r requirements.txt
playwright install chromium
```

### Browser doesn't open
```bash
# Reinstall browsers
playwright install --force chromium
```

### Download fails
- Check internet connection
- Verify sufficient disk space
- Try single episode first
- Check console for error messages
- Video URL is displayed if auto-download fails

### Permission denied on setup.sh
```bash
chmod +x setup.sh
./setup.sh
```

## 📜 Legal Notice

This tool is for **educational purposes only**. Users are responsible for:
- Complying with copyright laws
- Respecting website terms of service
- Ensuring legal right to download content
- Following local regulations

## 🤝 Contributing

Feel free to:
- Report issues
- Suggest improvements
- Submit pull requests
- Share feedback

## 📄 License

MIT License - Free to use, modify, and distribute

## 🙏 Credits

Built with:
- [Playwright](https://playwright.dev/) - Browser automation
- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/) - HTML parsing
- Python 3 - Programming language

---

**Questions?** Check the README.md or QUICKSTART.md for more details!
