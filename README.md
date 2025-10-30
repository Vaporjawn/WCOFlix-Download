# WCOFlix Downloader

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)](requirements.txt)
[![Playwright](https://img.shields.io/badge/automation-Playwright-2ea44f.svg)](https://playwright.dev/)

> A modular, automation-first downloader for [WCOFlix.tv](https://www.wcoflix.tv) with an open-source community focus.

## Quick Links

- [Getting Started](#getting-started)
- [Using the CLI](#using-the-cli)
- [Architecture & Docs](#documentation)
- [Contributing](#contributing)
- [Code of Conduct](CODE_OF_CONDUCT.md)

## Features

- **Batch downloads** for full series from a single URL.
- **Single-episode mode** for quick grabs.
- **Smart browser automation** using Playwright with popup suppression.
- **Aggressive ad blocking** and cleanup before each download.
- **Organized downloads** saved in a predictable directory structure.
- **Interactive CLI** that guides you through every step.
- **Modular package** (`wcoflix/`) ready for reuse in other tools and scripts.

## Requirements

- Python 3.8 or higher (Python 3.10+ recommended).
- Google Chrome, Chromium, or Microsoft Edge (managed automatically by Playwright).
- macOS, Linux, or Windows with Playwright support.

## Getting Started

### Option 1: Install from PyPI (Recommended)

```bash
pip install wcoflix-downloader
```

Then run:
```bash
wcoflix
```

### Option 2: Install from Source

1. **Clone the repository**
   ```bash
   git clone https://github.com/victorwilliams/WCOFlix-Download.git
   cd WCOFlix-Download
   ```
2. **Create a virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```
3. **Install dependencies**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   playwright install chromium
   ```
4. **Verify the install**
   ```bash
   python -m py_compile wcoflix/*.py
   python -c "from wcoflix import WCOFlixDownloader; print('✓ Package import works')"
   ```
   ```bash
   python -m py_compile wcoflix/*.py
   python -c "from wcoflix import WCOFlixDownloader; print('✓ Package import works')"
   ```

## Using the CLI

- **Quick start**
  ```bash
  ./run.sh
  ```

- **Manual invocation**
  ```bash
  source .venv/bin/activate
  python main.py
  ```

- **Legacy script** (kept for backwards compatibility)
  ```bash
  python wcoflix_downloader.py
  ```

When prompted for a URL, you can paste either a full series page or a specific episode:

- `https://www.wcoflix.tv/anime/squid-girl/season=all&lang=dub` downloads every episode in the series.
- `https://www.wcoflix.tv/squid-girl-episode-1-english-dubbed` downloads just that episode.

The CLI previews what it found, confirms before downloading, and shows live status updates for each episode.

## Project Structure

```
WCOFlix-Download/
├── main.py                   # CLI entry point
├── wcoflix/                  # Modular downloader package
│   ├── browser.py            # Playwright lifecycle management
│   ├── popup_handler.py      # Popup and advertisement blocking
│   ├── episode_extractor.py  # Series parsing helpers
│   ├── video_handler.py      # Video player automation
│   ├── video_downloader.py   # HTTP download utilities
│   ├── cli.py                # CLI presentation layer
│   └── downloader.py         # High-level orchestration
├── downloads/                # Created automatically for saved episodes
└── *.md                      # Architecture, developer, and process docs
```

## Documentation

- `ARCHITECTURE.md` — Module responsibilities and flow.
- `DEVELOPER_GUIDE.md` — Public API and extension hooks.
- `MODULE_DIAGRAM.md` — Visual overview of the downloader pipeline.
- `QUICKSTART.md` & `QUICK_START.md` — Step-by-step starter guides.
- `TESTING_CHECKLIST.md` — Suggested verification steps before releasing.
- `PROJECT_OVERVIEW.md` & `START_HERE.md` — Narrative walkthroughs of the project history.

## Development

- Activate your virtual environment and install dev tooling with `pip install -r requirements.txt`.
- Run the lightweight checks:
  ```bash
  python -m py_compile wcoflix/*.py
  python -c "from wcoflix import WCOFlixDownloader; print('✓ import works')"
  ```
- Add separate tests with `pytest` or your preferred framework—see `TESTING_CHECKLIST.md` for ideas.
- Keep modules focused on a single concern. If a new feature spans multiple domains, prefer adding helper modules over expanding existing ones.

## Troubleshooting

- **Playwright not installed**
  Run `pip install playwright` followed by `playwright install chromium`.

- **Need a visible browser for debugging**
  Comment out the `--headless=new` flag in `wcoflix/config.py`.

- **Download hangs or fails**
  The CLI prints the fallback URL whenever direct downloads fail so you can grab the episode manually.

- **Module import errors**
  Ensure your virtual environment is active before running the CLI.

See `QUICK_REFERENCE.md` for a longer troubleshooting matrix.

## Contributing

- Read the [Contributing Guide](CONTRIBUTING.md) for workflow details, testing expectations, and tips.
- Please follow the [Code of Conduct](CODE_OF_CONDUCT.md) in all interactions.
- Open an issue before large changes so we can coordinate direction and avoid duplicate efforts.
- Pull requests should include documentation updates and verification notes.

## Community & Support

- [Bug reports](https://github.com/victorwilliams/WCOFlix-Download/issues/new?template=bug_report.md) and [feature requests](https://github.com/victorwilliams/WCOFlix-Download/issues/new?template=feature_request.md) use issue templates so we can triage quickly.
- Discussions about roadmap ideas, integrations, or collaboration can happen in issues or GitHub Discussions.
- For security-related concerns, review the security policy link in `.github/ISSUE_TEMPLATE/config.yml` and contact the maintainers privately.

## Roadmap Ideas

- Expand automated test coverage with Playwright integration tests.
- Add a plugin layer for alternate video hosts.
- Surface download progress using a richer TUI experience.
- Package the downloader for PyPI distribution.

Want to work on something here? Open an issue and let us know!

## Legal & Ethical Use

This project is for educational and personal use. Be mindful of local laws and the terms of service for any site you interact with. The maintainers do not condone piracy or abusive automation against third-party services.

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

**Happy downloading! 🎬**

*Built with Python, Playwright, and a modular architecture for maintainability.*

*Maintained by [Victor Williams](https://github.com/Vaporjawn)*
