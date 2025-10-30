# Testing Checklist for Refactored Code

## ✅ Pre-Flight Checks

Before testing the refactored application, verify these prerequisites:

- [ ] **Virtual Environment Active**: `source venv/bin/activate` shows (venv) in prompt
- [ ] **Dependencies Installed**: `pip list` shows playwright, beautifulsoup4, lxml
- [ ] **Playwright Browsers Installed**: `playwright install chromium` completed
- [ ] **Syntax Verified**: `python -m py_compile wcoflix/*.py` passes
- [ ] **Import Test Passes**: `python -c "from wcoflix import WCOFlixDownloader; print('✓')"` succeeds

## 🧪 Module-Level Testing

### 1. Config Module (`wcoflix/config.py`)
```bash
python -c "
from wcoflix.config import BASE_URL, DOWNLOAD_DIR, TIMEOUT_PAGE_LOAD
print(f'✓ BASE_URL: {BASE_URL}')
print(f'✓ DOWNLOAD_DIR: {DOWNLOAD_DIR}')
print(f'✓ TIMEOUT_PAGE_LOAD: {TIMEOUT_PAGE_LOAD}')
"
```
**Expected**: All constants print correctly

### 2. Browser Module (`wcoflix/browser.py`)
```bash
python -c "
from wcoflix.browser import BrowserManager
mgr = BrowserManager()
mgr.start()
browser = mgr.get_browser()
print(f'✓ Browser started: {browser is not None}')
mgr.stop()
print('✓ Browser stopped')
"
```
**Expected**: Browser starts and stops without errors

### 3. URL Utils Module (`wcoflix/url_utils.py`)
```bash
python -c "
from wcoflix.url_utils import is_series_url, is_episode_url, sanitize_filename

# Test series URL detection
assert is_series_url('https://www.wcoflix.tv/anime/cowboy-bebop')
print('✓ Series URL detected correctly')

# Test episode URL detection
assert is_episode_url('https://www.wcoflix.tv/cowboy-bebop-episode-1-english-subbed')
print('✓ Episode URL detected correctly')

# Test filename sanitization
clean = sanitize_filename('Test: Video #1 (2024)')
assert clean == 'Test_Video_1_2024'
print(f'✓ Filename sanitized: {clean}')
"
```
**Expected**: All assertions pass

### 4. Episode Extractor Module (`wcoflix/episode_extractor.py`)
**Note**: Requires active browser and real URL
```bash
python << 'EOF'
from wcoflix.browser import BrowserManager
from wcoflix.episode_extractor import extract_episode_links

mgr = BrowserManager()
try:
    mgr.start()
    browser = mgr.get_browser()

    # Use a real series URL for testing
    series_url = "https://www.wcoflix.tv/anime/cowboy-bebop"
    episodes = extract_episode_links(browser, series_url)

    print(f"✓ Extracted {len(episodes)} episodes")
    if episodes:
        print(f"✓ First episode: {episodes[0][:50]}...")
finally:
    mgr.stop()
EOF
```
**Expected**: List of episode URLs extracted

## 🎯 Integration Testing

### Test 1: Single Episode Download (Critical Path)
```bash
./run.sh
# When prompted, paste an episode URL like:
# https://www.wcoflix.tv/cowboy-bebop-episode-1-english-subbed
```

**Verification Checklist**:
- [ ] Browser starts successfully
- [ ] Episode page loads
- [ ] Popups are blocked/closed
- [ ] 12-second wait completes
- [ ] Video player interaction succeeds
- [ ] Video URL extracted
- [ ] Download starts with progress
- [ ] File appears in downloads/ folder
- [ ] File has correct name
- [ ] Browser closes cleanly

### Test 2: Series Download (Full Workflow)
```bash
./run.sh
# When prompted, paste a series URL like:
# https://www.wcoflix.tv/anime/cowboy-bebop
```

**Verification Checklist**:
- [ ] Browser starts successfully
- [ ] Series page loads
- [ ] Episode links extracted correctly
- [ ] Count of episodes displayed
- [ ] Batch download begins
- [ ] Each episode downloads sequentially
- [ ] Progress shown for each episode
- [ ] All episodes in downloads/ folder
- [ ] Browser closes cleanly

### Test 3: Fail-Fast Behavior
```bash
./run.sh
# When prompted, paste an invalid URL like:
# https://www.wcoflix.tv/nonexistent-episode
```

**Verification Checklist**:
- [ ] Error message displayed
- [ ] No crash or hang
- [ ] Browser closes properly
- [ ] Ready for next URL

### Test 4: Quit/Exit Command
```bash
./run.sh
# When prompted, type: quit
```

**Verification Checklist**:
- [ ] "Exiting..." message shown
- [ ] Browser closes gracefully
- [ ] Script terminates cleanly
- [ ] No error messages

## 🔍 Regression Testing (vs. Original)

Compare behavior with original monolithic version:

### Popup Handling
- [ ] All 20+ popup selectors still work
- [ ] Navigation blocking still active
- [ ] Route blocking still functional
- [ ] Event handlers still fire

### Video Interaction
- [ ] 3-click strategy still executes
- [ ] Play button clicking works
- [ ] Video URL extraction succeeds
- [ ] JavaScript triggers still fire
- [ ] Right-click automation works

### Download Process
- [ ] Cookie transfer works
- [ ] Progress tracking displays
- [ ] Chunk download works (8KB)
- [ ] File naming correct
- [ ] Error handling intact

### CLI Behavior
- [ ] URL polling works
- [ ] Series detection works
- [ ] Episode detection works
- [ ] Batch processing works
- [ ] Fail-fast works
- [ ] Quit commands work

## 🐛 Error Condition Testing

### Test Invalid Inputs
```bash
./run.sh
```

Try these URLs and verify graceful handling:
- [ ] Empty string: (just press Enter)
- [ ] Invalid URL: `not-a-url`
- [ ] Wrong domain: `https://www.youtube.com/watch?v=abc`
- [ ] 404 page: `https://www.wcoflix.tv/does-not-exist`

**Expected**: Error messages, no crashes

### Test Network Issues
- [ ] Disconnect internet → Verify timeout handling
- [ ] Slow connection → Verify timeout extensions work
- [ ] Partial download → Verify error handling

### Test File System Issues
- [ ] Read-only downloads/ → Verify permission error
- [ ] Disk full → Verify space error handling
- [ ] Long filenames → Verify truncation/sanitization

## 📊 Performance Testing

### Memory Leak Check
```bash
# Run multiple episodes and monitor memory
./run.sh
# Download 5+ episodes and check memory doesn't grow excessively
```
- [ ] Memory usage stable across multiple downloads
- [ ] No significant memory growth
- [ ] Browser cleanup works

### Browser Reuse
```bash
# Verify browser instance reused across episodes
./run.sh
# Download a series - browser should stay open
```
- [ ] Single browser instance for entire series
- [ ] No browser restarts between episodes
- [ ] Clean shutdown at end

## 🔄 Backward Compatibility Testing

### Test Legacy Entry Point
```bash
python wcoflix_downloader.py
```
**Verification**:
- [ ] Deprecation warning shows
- [ ] Redirects to main.py functionality
- [ ] All features still work
- [ ] Same behavior as main.py

### Test Old Import Style
```python
python -c "
from wcoflix_downloader import WCOFlixDownloader
downloader = WCOFlixDownloader()
print('✓ Legacy import works')
"
```
**Expected**: No errors, warning shown

## 📝 Code Quality Checks

### Syntax Verification
```bash
python -m py_compile wcoflix/*.py main.py
```
- [ ] All files compile without syntax errors

### Import Verification
```bash
python -c "
from wcoflix import (
    config, browser, url_utils, episode_extractor,
    popup_handler, video_handler, video_downloader,
    episode_downloader, cli, downloader
)
print('✓ All modules importable')
"
```
- [ ] All modules import successfully

### Module Dependencies
```bash
python -c "
import sys
sys.path.insert(0, 'wcoflix')

# Each module should import without errors
import config
import browser
import url_utils
import episode_extractor
import popup_handler
import video_handler
import video_downloader
import episode_downloader
import cli
import downloader

print('✓ All modules have correct dependencies')
"
```
- [ ] No circular dependencies
- [ ] No missing imports

## 🎨 User Experience Testing

### CLI Clarity
- [ ] Welcome message clear
- [ ] Instructions helpful
- [ ] Progress updates informative
- [ ] Error messages actionable
- [ ] Success confirmations satisfying

### File Organization
- [ ] downloads/ folder created automatically
- [ ] File names readable and meaningful
- [ ] No duplicate files
- [ ] Consistent naming convention

## 📋 Final Acceptance Criteria

Before declaring refactoring complete:

### Functionality
- [ ] All original features work identically
- [ ] No regression in behavior
- [ ] Same error handling
- [ ] Same user experience

### Code Quality
- [ ] All modules compile
- [ ] All imports work
- [ ] No syntax errors
- [ ] Proper module organization

### Documentation
- [ ] README.md updated
- [ ] ARCHITECTURE.md complete
- [ ] MODULE_DIAGRAM.md clear
- [ ] DEVELOPER_GUIDE.md helpful
- [ ] REFACTORING_SUMMARY.md accurate

### Compatibility
- [ ] Legacy code still works
- [ ] Backward compatible API
- [ ] Deprecation warnings clear
- [ ] Migration path documented

## 🚀 Sign-Off

Once all tests pass:

```
✅ Module-level tests: PASS
✅ Integration tests: PASS
✅ Regression tests: PASS
✅ Error handling tests: PASS
✅ Performance tests: PASS
✅ Backward compatibility: PASS
✅ Code quality: PASS
✅ Documentation: PASS

REFACTORING STATUS: ✅ COMPLETE AND VERIFIED
```

## 🔧 If Tests Fail

For each failing test:
1. **Identify the module**: Which module is causing the issue?
2. **Isolate the problem**: Can you reproduce with just that module?
3. **Check the diff**: Compare with original monolithic code
4. **Debug independently**: Use print statements in the specific module
5. **Fix and retest**: Make changes only to affected module
6. **Verify no side effects**: Re-run all tests

**Benefit of modular structure**: Issues are isolated to specific files!
