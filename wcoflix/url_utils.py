"""
URL validation and parsing utilities
"""

import re
from urllib.parse import urlparse

from .config import BASE_URL


def is_series_url(url: str) -> bool:
    """Check if URL is a series page (contains /anime/)"""
    return '/anime/' in url


def is_episode_url(url: str) -> bool:
    """Check if URL is an episode page"""
    return '/anime/' not in url and BASE_URL in url


def sanitize_filename(filename: str) -> str:
    """Remove invalid characters from filename, replacing with underscores"""
    # Replace invalid characters with underscores
    filename = re.sub(r'[<>:"/\\|?*#]', '_', filename)
    # Replace whitespace with underscores
    filename = re.sub(r'\s+', '_', filename)
    # Remove consecutive underscores
    filename = re.sub(r'_+', '_', filename)
    return filename.strip('_')


def extract_title_from_url(url: str) -> str:
    """Extract a clean title from the URL"""
    path = urlparse(url).path
    # Remove leading slash and get the last part
    title = path.strip('/').split('/')[-1]
    # Keep hyphens as they're part of the episode identifier
    return sanitize_filename(title)
