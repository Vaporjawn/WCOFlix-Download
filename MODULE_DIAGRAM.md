# WCOFlix Downloader - Module Architecture Diagram

```
┌────────────────────────────────────────────────────────────────┐
│                         main.py                                 │
│                    (Entry Point - 27 lines)                     │
└────────────────────────────┬───────────────────────────────────┘
                             │
                             ▼
┌────────────────────────────────────────────────────────────────┐
│              wcoflix.WCOFlixDownloader                          │
│                  (Wrapper - 63 lines)                           │
└────────────────────────────┬───────────────────────────────────┘
                             │
                             ▼
┌────────────────────────────────────────────────────────────────┐
│                      wcoflix.cli.run_cli()                      │
│               (Command Line Interface - 103 lines)              │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ • Interactive URL input loop                             │  │
│  │ • Series/Episode URL detection                           │  │
│  │ • Batch download coordination                            │  │
│  │ • Fail-fast error handling                               │  │
│  └──────────────────────────────────────────────────────────┘  │
└─┬──────────────────┬────────────────────┬─────────────────────┘
  │                  │                    │
  ▼                  ▼                    ▼
┌─────────────┐ ┌──────────────┐ ┌────────────────────────┐
│wcoflix.     │ │wcoflix.      │ │wcoflix.                │
│browser      │ │url_utils     │ │episode_extractor       │
│             │ │              │ │                        │
│(44 lines)   │ │(37 lines)    │ │(56 lines)              │
│             │ │              │ │                        │
│BrowserMgr   │ │• is_series   │ │extract_episode_links() │
│• start()    │ │• is_episode  │ │                        │
│• stop()     │ │• sanitize    │ │Uses BeautifulSoup to   │
│• get()      │ │• extract     │ │parse series pages and  │
│             │ │              │ │collect episode URLs    │
└─────────────┘ └──────────────┘ └────────────────────────┘
                                              │
                                              ▼
                            ┌────────────────────────────────────┐
                            │wcoflix.episode_downloader          │
                            │                                    │
                            │download_episode() (135 lines)      │
                            │                                    │
                            │Complete Episode Download Flow:     │
                            │                                    │
                            │ 1. Navigate to episode page        │
                            │ 2. Setup popup blocking            │
                            │ 3. Close existing popups           │
                            │ 4. Wait 12 seconds for premium     │
                            │ 5. Interact with video player      │
                            │ 6. Extract video URL               │
                            │ 7. Download video file             │
                            │ 8. Fallback to manual if needed    │
                            └─┬──────────────┬──────────────┬────┘
                              │              │              │
                ┌─────────────┘              │              └─────────────┐
                ▼                            ▼                            ▼
┌──────────────────────────┐  ┌──────────────────────┐  ┌──────────────────────┐
│wcoflix.popup_handler     │  │wcoflix.video_handler │  │wcoflix.video_        │
│                          │  │                      │  │downloader            │
│(118 lines)               │  │(191 lines)           │  │                      │
│                          │  │                      │  │(61 lines)            │
│close_popups()            │  │interact_with_video() │  │                      │
│• 20+ popup selectors     │  │• 3-click strategy    │  │download_video()      │
│• Aggressive removal      │  │• Click interactions  │  │• urllib HTTP request │
│• Multiple strategies     │  │                      │  │• Cookie management   │
│                          │  │extract_video_url()   │  │• Progress tracking   │
│setup_popup_blocking()    │  │• Source extraction   │  │• Error handling      │
│• Route blocking          │  │• Multiple attempts   │  │• Chunk download      │
│• Navigation control      │  │                      │  │  (8KB chunks)        │
│• Event handlers          │  │trigger_video_save()  │  │                      │
│                          │  │• JS + Right-click    │  │                      │
│                          │  │• Auto download       │  │                      │
│                          │  │                      │  │                      │
│                          │  │_click_play_button()  │  │                      │
│                          │  │• Helper function     │  │                      │
└──────────────────────────┘  └──────────────────────┘  └──────────────────────┘


┌────────────────────────────────────────────────────────────────┐
│                     wcoflix.config                              │
│                  (Configuration - 28 lines)                     │
│                                                                 │
│  Constants used by all modules:                                │
│  • BASE_URL = "https://www.wcoflix.tv"                         │
│  • DOWNLOAD_DIR = "downloads"                                  │
│  • TIMEOUT_PAGE_LOAD = 30000                                   │
│  • WAIT_PREMIUM_POPUP = 12000                                  │
│  • TIMEOUT_VIDEO_INTERACTION = 15000                           │
│  • DOWNLOAD_CHUNK_SIZE = 8192                                  │
│  • BROWSER_ARGS (headless, popup blocking, etc.)               │
└────────────────────────────────────────────────────────────────┘


════════════════════════════════════════════════════════════════
                        Legacy Compatibility
════════════════════════════════════════════════════════════════

┌────────────────────────────────────────────────────────────────┐
│              wcoflix_downloader.py (DEPRECATED)                 │
│                    (Legacy Wrapper - 30 lines)                  │
│                                                                 │
│  • Shows deprecation warning                                   │
│  • Imports from wcoflix package                                │
│  • Maintains backward compatibility                            │
│  • Redirects to main.py                                        │
└────────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

```
User Input (URL)
    │
    ▼
┌─────────────────────┐
│  CLI Input Loop     │  ◄─── Polls for URLs continuously
└──────┬──────────────┘
       │
       ▼
┌─────────────────────┐
│  URL Type Detection │
│  (Series/Episode)   │
└──────┬──────────────┘
       │
       ├─── Series URL ───┐
       │                  │
       │                  ▼
       │         ┌──────────────────┐
       │         │ Extract Episodes │
       │         │  (BeautifulSoup) │
       │         └────────┬─────────┘
       │                  │
       │                  ▼
       │         ┌──────────────────┐
       │         │  Episode URLs    │
       │         │  [url1, url2...] │
       │         └────────┬─────────┘
       │                  │
       └─── Episode URL ──┤
                          │
                          ▼
                 ┌────────────────────┐
                 │  Browser Navigate  │
                 └─────────┬──────────┘
                           │
                           ▼
                 ┌────────────────────┐
                 │  Setup Popup Block │
                 └─────────┬──────────┘
                           │
                           ▼
                 ┌────────────────────┐
                 │   Close Popups     │
                 └─────────┬──────────┘
                           │
                           ▼
                 ┌────────────────────┐
                 │  Wait 12 seconds   │
                 │  (Premium Popup)   │
                 └─────────┬──────────┘
                           │
                           ▼
                 ┌────────────────────┐
                 │  Interact with     │
                 │  Video Player      │
                 │  (3-click strategy)│
                 └─────────┬──────────┘
                           │
                           ▼
                 ┌────────────────────┐
                 │  Extract Video URL │
                 │  from <video> tag  │
                 └─────────┬──────────┘
                           │
                           ▼
                 ┌────────────────────┐
                 │  Download Video    │
                 │  (urllib + cookies)│
                 └─────────┬──────────┘
                           │
                           ▼
                 ┌────────────────────┐
                 │   Save to File     │
                 │   (downloads/)     │
                 └────────────────────┘
```

## Module Size Comparison

```
Before Refactoring:
┌─────────────────────────────────────┐
│  wcoflix_downloader.py  (~710 lines)│
│  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │
└─────────────────────────────────────┘

After Refactoring:
┌────────────┬────────────┬────────────┬────────────┐
│video_      │episode_    │popup_      │cli.py      │
│handler.py  │downloader  │handler.py  │(103 lines) │
│(191 lines) │(135 lines) │(118 lines) │            │
├────────────┼────────────┼────────────┼────────────┤
│downloader  │video_      │episode_    │browser.py  │
│.py         │downloader  │extractor   │(44 lines)  │
│(63 lines)  │(61 lines)  │(56 lines)  │            │
├────────────┼────────────┼────────────┼────────────┤
│url_utils   │config.py   │__init__.py │            │
│(37 lines)  │(28 lines)  │(6 lines)   │            │
└────────────┴────────────┴────────────┴────────────┘

Average module size: ~80 lines (much easier to understand!)
```

## Dependency Graph

```
config.py
  ↑ (used by all modules)
  │
  ├─── browser.py
  │      ↑
  │      │
  ├─── url_utils.py
  │      ↑
  │      │
  ├─── popup_handler.py
  │      ↑
  │      │
  ├─── video_handler.py
  │      ↑
  │      │
  ├─── video_downloader.py
  │      ↑
  │      │
  ├─── episode_extractor.py
  │      ↑
  │      │
  └─── episode_downloader.py
         ↑ (orchestrates above modules)
         │
      cli.py
         ↑ (uses episode_downloader)
         │
    downloader.py
         ↑ (wrapper around cli)
         │
      main.py
      (entry point)
```

## Key Architectural Decisions

### 1. **Separation of Concerns**
Each module has a single, well-defined responsibility.

### 2. **Configuration Centralization**
All constants and timeouts in `config.py` for easy tuning.

### 3. **Browser Lifecycle Management**
Dedicated `BrowserManager` class handles Playwright complexities.

### 4. **Layered Architecture**
- **Presentation Layer**: `cli.py` (user interaction)
- **Business Logic Layer**: `episode_downloader.py` (workflow orchestration)
- **Service Layer**: `video_handler.py`, `popup_handler.py`, `video_downloader.py`
- **Utility Layer**: `url_utils.py`, `browser.py`
- **Configuration Layer**: `config.py`

### 5. **Backward Compatibility**
Original API preserved through wrapper classes.

### 6. **Fail-Fast Philosophy**
Errors propagate quickly rather than silently failing.

### 7. **Modularity for Testing**
Each function can be tested independently with mocks.
