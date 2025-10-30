"""
Episode link extraction from series pages
"""

from typing import List
from urllib.parse import urljoin
from playwright.sync_api import Browser
from bs4 import BeautifulSoup

from .config import BASE_URL, TIMEOUT_PAGE_LOAD, WAIT_DYNAMIC_CONTENT


def extract_episode_links(browser: Browser, series_url: str) -> List[str]:
    """
    Extract all episode links from a series page

    Args:
        browser: Playwright browser instance
        series_url: URL of the series page

    Returns:
        List of episode URLs
    """
    print(f"Fetching episode list from: {series_url}")

    page = browser.new_page()
    try:
        page.goto(series_url, wait_until="domcontentloaded", timeout=TIMEOUT_PAGE_LOAD)
        page.wait_for_timeout(WAIT_DYNAMIC_CONTENT)

        html = page.content()
        soup = BeautifulSoup(html, 'html.parser')

        # Find all episode links
        episode_links = []

        # Look for links in the episode list section
        for link in soup.find_all('a', href=True):
            href = link['href']
            # Episode links typically don't contain '/anime/' and have episode patterns
            if (href.startswith('http') and
                'wcoflix.tv' in href and
                '/anime/' not in href and
                ('episode' in href.lower() or 'ova' in href.lower())):
                if href not in episode_links:
                    episode_links.append(href)
            elif href.startswith('/') and 'episode' in href.lower():
                full_url = urljoin(BASE_URL, href)
                if full_url not in episode_links:
                    episode_links.append(full_url)

        print(f"Found {len(episode_links)} episodes")
        return episode_links

    except Exception as e:
        print(f"Error extracting episode links: {e}")
        return []
    finally:
        page.close()
