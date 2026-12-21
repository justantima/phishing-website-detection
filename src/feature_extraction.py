
import re
import ipaddress
from urllib.parse import urlsplit


# Suspicious words sometimes found in phishing URLs
SUSPICIOUS_KEYWORDS = [
    "login",
    "verify",
    "account",
    "update",
    "secure",
    "banking",
    "signin",
    "password",
    "confirm",
    "wallet",
    "payment",
    "authenticate",
]


def parse_url(url):
    """
    Parse a URL into hostname, path and query.
    """

    if not isinstance(url, str) or not url.strip():
        raise ValueError("URL must be a non-empty string.")

    url = url.strip()

    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", url):
        url = "http://" + url

    try:
        parsed = urlsplit(url)
        hostname = parsed.hostname or ""
    except ValueError as error:
        raise ValueError("Invalid URL format.") from error

    return hostname, parsed.path, parsed.query


def get_url_length(url):
    """Calculate total URL length."""
    return len(url.strip())


def get_hostname_length(url):
    """Calculate hostname length."""
    hostname, _, _ = parse_url(url)
    return len(hostname)


def count_dots(url):
    """Count dots in URL."""
    return url.count(".")


def count_hyphens(url):
    """Count hyphens in URL."""
    return url.count("-")


def count_digits(url):
    """Count digits in URL."""
    return sum(character.isdigit() for character in url)


def count_at_symbol(url):
    """Count @ symbols in URL."""
    return url.count("@")


def count_question_marks(url):
    """Count question marks in URL."""
    return url.count("?")


def count_equals(url):
    """Count equals symbols in URL."""
    return url.count("=")


def count_ampersands(url):
    """Count ampersands in URL."""
    return url.count("&")


def count_percent(url):
    """Count percent symbols in URL."""
    return url.count("%")


def count_slashes(url):
    """Count forward slashes in URL."""
    return url.count("/")


def count_subdomains(url):
    """Estimate the number of subdomains in the hostname."""
    hostname, _, _ = parse_url(url)

    if not hostname:
        return 0

    parts = hostname.split(".")
    return max(len(parts) - 2, 0)


def is_ip_address(url):
    """Check whether the hostname is an IP address."""
    hostname, _, _ = parse_url(url)

    try:
        ipaddress.ip_address(hostname)
        return 1
    except ValueError:
        return 0


def uses_https(url):
    """Check whether the URL uses HTTPS."""
    url = url.strip()
    return int(url.lower().startswith("https://"))


def count_path_segments(url):
    """Count non-empty URL path segments."""
    _, path, _ = parse_url(url)

    return len([part for part in path.split("/") if part])


def get_query_length(url):
    """Calculate the length of the query section."""
    _, _, query = parse_url(url)
    return len(query)


def has_punycode(url):
    """Check whether the hostname contains punycode."""
    hostname, _, _ = parse_url(url)
    return int("xn--" in hostname.lower())


def count_suspicious_keywords(url):
    """Count suspicious keywords present in the URL."""
    url_lower = url.lower()

    return sum(
        keyword in url_lower
        for keyword in SUSPICIOUS_KEYWORDS
    )


def extract_features(url):
    """
    Extract all URL-based numerical features.

    Returns a dictionary of features.
    """

    return {
        "url_length": get_url_length(url),
        "hostname_length": get_hostname_length(url),
        "dot_count": count_dots(url),
        "hyphen_count": count_hyphens(url),
        "digit_count": count_digits(url),
        "at_count": count_at_symbol(url),
        "question_mark_count": count_question_marks(url),
        "equals_count": count_equals(url),
        "ampersand_count": count_ampersands(url),
        "percent_count": count_percent(url),
        "slash_count": count_slashes(url),
        "subdomain_count": count_subdomains(url),
        "is_ip_address": is_ip_address(url),
        "uses_https": uses_https(url),
        "path_segment_count": count_path_segments(url),
        "query_length": get_query_length(url),
        "has_punycode": has_punycode(url),
        "suspicious_keyword_count": count_suspicious_keywords(url),
    }
