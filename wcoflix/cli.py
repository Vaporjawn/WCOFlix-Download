"""
Command-line interface for WCOFlix downloader
"""

from .config import BASE_URL, DOWNLOAD_DIR
from .browser import BrowserManager
from .url_utils import is_series_url, is_episode_url
from .episode_extractor import extract_episode_links
from .episode_downloader import download_episode


def run_cli(headless: bool = False):
    """
    Run the interactive CLI

    Args:
        headless: Run browser in headless mode
    """
    print("=" * 60)
    print("WCOFlix Video Downloader")
    print("=" * 60)
    print()
    print("Paste a URL and press Enter:")
    print("  • Series: https://www.wcoflix.tv/anime/squid-girl/season=all&lang=dub")
    print("  • Episode: https://www.wcoflix.tv/squid-girl-episode-1-english-dubbed")
    print()
    print("Type 'quit' or 'exit' to stop")
    print("=" * 60)
    print()

    browser_manager = BrowserManager(headless=headless)
    browser_manager.start()

    try:
        browser = browser_manager.get_browser()

        while True:
            try:
                url = input("\nPaste URL: ").strip()

                if not url:
                    continue

                if url.lower() in ['quit', 'exit', 'q']:
                    print("Exiting...")
                    break

                if BASE_URL not in url:
                    print("❌ Invalid URL. Must be from wcoflix.tv")
                    continue

                # Determine if it's a series or episode
                if is_series_url(url):
                    # Series - download all episodes
                    episode_links = extract_episode_links(browser, url)

                    if not episode_links:
                        print("❌ No episodes found")
                        continue

                    print(f"\nFound {len(episode_links)} episodes")
                    print("Starting download of all episodes...\n")
                    print("⚠️  Note: Download will stop if any episode fails\n")

                    successful = 0
                    failed = 0

                    for i, episode_url in enumerate(episode_links, 1):
                        if download_episode(browser, episode_url, i):
                            successful += 1
                        else:
                            failed += 1
                            print("\n❌ Download failed - stopping batch download")
                            print("   Fix the issue and try again\n")
                            break  # Stop on first failure

                    print(f"\n{'=' * 60}")
                    print(f"Download Summary:")
                    print(f"  ✓ Successful: {successful}")
                    print(f"  ✗ Failed: {failed}")
                    if failed > 0:
                        print(f"  ⚠️  Stopped early due to failure")
                    print(f"  📁 Location: {DOWNLOAD_DIR.absolute()}")
                    print(f"{'=' * 60}")
                else:
                    # Single episode
                    download_episode(browser, url)
                    print(f"\n📁 Downloads saved to: {DOWNLOAD_DIR.absolute()}")

            except KeyboardInterrupt:
                print("\n\nInterrupted by user")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                continue

    finally:
        browser_manager.stop()
        print("\nBrowser closed. Goodbye!")


def main():
    """Entry point for the wcoflix command"""
    run_cli()


if __name__ == "__main__":
    main()
