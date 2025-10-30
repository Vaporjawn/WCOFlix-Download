# WCOFlix Downloader - Refactored Modular Architecture

## 📁 Project Structure

```
WCOFlix-Download/
├── main.py                      # Main entry point (use this!)
├── wcoflix_downloader.py        # Legacy entry point (deprecated)
├── wcoflix/                     # Modular package
│   ├── __init__.py             # Package initialization
│   ├── config.py               # Configuration constants
│   ├── browser.py              # Browser management
│   ├── url_utils.py            # URL validation and parsing
│   ├── episode_extractor.py   # Series page parsing
│   ├── popup_handler.py        # Popup and ad blocking
│   ├── video_handler.py        # Video player interaction
│   ├── video_downloader.py     # Video file download
│   ├── episode_downloader.py   # Episode download orchestration
│   ├── cli.py                  # Command-line interface
│   └── downloader.py           # Main downloader class
├── setup.sh                     # Setup script
├── run.sh                       # Convenience runner
├── requirements.txt             # Dependencies
└── downloads/                   # Downloaded videos
```

## 🎯 Module Responsibilities

### **main.py** - Entry Point
- Application startup
- Imports and initializes WCOFlixDownloader
- Handles Playwright import errors

### **wcoflix/config.py** - Configuration
- Base URLs and constants
- Timeout settings
- Download parameters
- Browser arguments

### **wcoflix/browser.py** - Browser Management
- `BrowserManager` class
- Browser lifecycle (start/stop)
- Playwright initialization
- Download directory setup

### **wcoflix/url_utils.py** - URL Utilities
- `is_series_url()` - Detect series pages
- `is_episode_url()` - Detect episode pages
- `sanitize_filename()` - Clean filenames
- `extract_title_from_url()` - Parse titles from URLs

### **wcoflix/episode_extractor.py** - Episode Extraction
- `extract_episode_links()` - Parse series pages
- BeautifulSoup HTML parsing
- Episode link collection

### **wcoflix/popup_handler.py** - Popup Management
- `close_popups()` - Aggressive popup closing
- `setup_popup_blocking()` - Event handlers
- Route blocking for navigation control
- Multiple popup closing strategies

### **wcoflix/video_handler.py** - Video Interaction
- `interact_with_video()` - Multi-click strategy
- `extract_video_url()` - Video source extraction
- `trigger_video_save()` - Automated download triggers
- `_click_play_button()` - Play button interaction

### **wcoflix/video_downloader.py** - File Download
- `download_video()` - HTTP download with urllib
- Progress tracking
- Cookie management
- Error handling

### **wcoflix/episode_downloader.py** - Episode Orchestration
- `download_episode()` - Complete episode workflow
- Popup blocking setup
- 12-second wait handling
- Manual download fallback

### **wcoflix/cli.py** - User Interface
- `run_cli()` - Interactive command-line interface
- URL input polling
- Batch download management
- Fail-fast error handling

### **wcoflix/downloader.py** - Main Class
- `WCOFlixDownloader` class - Legacy compatibility wrapper
- Delegates to modular functions
- Maintains original API

## 🚀 Usage

### Recommended (New Entry Point)
```bash
./run.sh
# or
python main.py
```

### Legacy (Still Works)
```bash
python wcoflix_downloader.py
```

## 🔧 Development

### Adding New Features
1. **Configuration**: Add constants to `config.py`
2. **Browser Features**: Extend `browser.py`
3. **URL Parsing**: Add utilities to `url_utils.py`
4. **Popup Handling**: Enhance `popup_handler.py`
5. **Video Interaction**: Extend `video_handler.py`
6. **Download Logic**: Modify `video_downloader.py`

### Testing Individual Modules
```bash
# Activate virtual environment
source venv/bin/activate

# Test specific module
python -m wcoflix.browser
python -m wcoflix.video_handler

# Compile check all modules
python -m py_compile wcoflix/*.py
```

## 📦 Module Dependencies

```
main.py
  └── wcoflix.WCOFlixDownloader
        └── wcoflix.cli.run_cli()
              ├── wcoflix.browser.BrowserManager
              ├── wcoflix.url_utils (is_series_url, is_episode_url)
              ├── wcoflix.episode_extractor.extract_episode_links()
              └── wcoflix.episode_downloader.download_episode()
                    ├── wcoflix.url_utils.extract_title_from_url()
                    ├── wcoflix.popup_handler (close_popups, setup_popup_blocking)
                    ├── wcoflix.video_handler (interact_with_video, extract_video_url)
                    └── wcoflix.video_downloader.download_video()
```

## 🎨 Benefits of Modular Structure

### Maintainability
- **Single Responsibility**: Each module has one clear purpose
- **Easy Navigation**: Find code quickly by function
- **Isolated Changes**: Modify one module without affecting others

### Testability
- **Unit Testing**: Test individual functions in isolation
- **Mocking**: Easy to mock dependencies
- **Test Organization**: Tests can mirror module structure

### Reusability
- **Import Specific Functions**: Use only what you need
- **Library Usage**: Can import modules in other projects
- **Component Composition**: Build new features from existing modules

### Scalability
- **Team Collaboration**: Multiple developers can work on different modules
- **Code Review**: Easier to review smaller, focused changes
- **Documentation**: Each module has clear documentation

## 🔄 Migration Guide

### Old Monolithic Approach
```python
# Everything in one class
downloader = WCOFlixDownloader()
downloader.start_browser()
downloader.download_episode(url)
```

### New Modular Approach
```python
# Use individual modules as needed
from wcoflix.browser import BrowserManager
from wcoflix.episode_downloader import download_episode

browser_manager = BrowserManager()
browser_manager.start()
browser = browser_manager.get_browser()
download_episode(browser, url)
```

### Legacy Compatibility
The old API still works unchanged:
```python
# Still supported!
from wcoflix import WCOFlixDownloader
downloader = WCOFlixDownloader()
downloader.run_cli()
```

## 🛠️ Refactoring Principles Applied

1. **Separation of Concerns**: Each module handles one aspect
2. **DRY (Don't Repeat Yourself)**: Shared code in utilities
3. **Configuration Management**: Centralized in config.py
4. **Dependency Injection**: Functions receive dependencies as parameters
5. **Single Source of Truth**: Constants defined once in config.py
6. **Behavior Preservation**: All original functionality maintained
7. **Backward Compatibility**: Legacy code still works

## 📊 Code Metrics

- **Original**: 1 file, ~710 lines
- **Refactored**: 11 modules, organized by function
- **Average Module Size**: ~60-80 lines (easy to understand)
- **Test Coverage**: Ready for comprehensive unit testing
- **Cyclomatic Complexity**: Reduced through separation

## 🎯 Next Steps

1. ✅ **Refactoring Complete**: Modular structure implemented
2. 🔜 **Unit Tests**: Add pytest test suite
3. 🔜 **Type Hints**: Add comprehensive type annotations
4. 🔜 **Documentation**: Add docstring examples
5. 🔜 **CI/CD**: Set up automated testing

## 📝 Notes

- **Legacy Code**: `wcoflix_downloader.py` shows deprecation warning
- **Entry Point**: Use `main.py` for new code
- **Imports**: Use `from wcoflix import ...` for clean imports
- **Testing**: Each module can be tested independently
- **Extensions**: Easy to add new features in focused modules
