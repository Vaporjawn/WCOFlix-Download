# 🚀 WCOFlix Downloader - Quick Reference

## First Time Setup ✅ COMPLETED!

```bash
./setup.sh  # ✅ Done!
```

---

## How to Use (2 steps)

### 1️⃣ Start the downloader

```bash
./run.sh
```

### 2️⃣ Paste a URL

**For entire series:**
```
https://www.wcoflix.tv/anime/squid-girl/season=all&lang=dub
```

**For single episode:**
```
https://www.wcoflix.tv/squid-girl-episode-1-english-dubbed
```

---

## Common Commands

```bash
# Run downloader (easy way)
./run.sh

# Run downloader (manual way)
source venv/bin/activate
python wcoflix_downloader.py
deactivate

# Test your setup
source venv/bin/activate
python test_setup.py
deactivate
```

---

## What Happens

1. Browser opens automatically ✅
2. Navigates to your URL ✅
3. Closes popups/ads ✅
4. Waits 12 seconds (site requirement) ✅
5. Finds video player ✅
6. Downloads video ✅
7. Saves to `downloads/` folder ✅

---

## Downloads Location

```
/Users/victorwilliams/Documents/GitHub/WCOFlix-Download/downloads/
```

---

## Exit

Type `quit` or `exit` or press `Ctrl+C`

---

## Need Help?

- **Full docs**: `README.md`
- **Quick start**: `QUICKSTART.md`
- **Overview**: `PROJECT_OVERVIEW.md`

---

**Ready to download? Run:** `./run.sh`
