"""Browser automation community components."""

from __future__ import annotations

from urllib.parse import urlparse, urlunparse


def redact_browser_url(url: str | None) -> str:
    """Remove query and fragment from a URL for logging."""
    if not url:
        return ""
    try:
        parsed = urlparse(url)
        netloc = parsed.netloc
        # Strip userinfo from netloc if present
        if "@" in netloc:
            netloc = netloc.split("@")[-1]
        return urlunparse((parsed.scheme, netloc, parsed.path, "", "", ""))
    except Exception:
        return url
