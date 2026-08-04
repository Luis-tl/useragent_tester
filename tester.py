import argparse
from dataclasses import dataclass
from urllib.parse import urlparse

import requests


DEFAULT_TIMEOUT = 10

BLOCK_STATUS_CODES = {
    401,
    403,
    406,
    429,
    451,
}

BLOCK_INDICATORS = {
    "access denied",
    "forbidden",
    "captcha",
    "unusual traffic",
    "temporarily blocked",
    "request blocked",
    "bot detected",
}


USER_AGENTS = {
    # Search engines
    "Googlebot": (
        "Mozilla/5.0 (compatible; Googlebot/2.1; "
        "+http://www.google.com/bot.html)"
    ),
    "Googlebot-Image": "Googlebot-Image/1.0",
    "Googlebot-Mobile": (
        "Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/41.0.2272.96 Mobile Safari/537.36 "
        "(compatible; Googlebot/2.1; "
        "+http://www.google.com/bot.html)"
    ),
    "Bingbot": (
        "Mozilla/5.0 (compatible; bingbot/2.0; "
        "+http://www.bing.com/bingbot.htm)"
    ),
    "EcosiaBot": (
        "Mozilla/5.0 (compatible; ecosia/2.0; "
        "+https://ecosia.org/bot)"
    ),
    "DuckDuckBot": (
        "Mozilla/5.0 (compatible; DuckDuckBot/1.0; "
        "+http://duckduckgo.com/duckduckbot.html)"
    ),
    "Yahoo! Slurp": (
        "Mozilla/5.0 (compatible; Yahoo! Slurp; "
        "http://help.yahoo.com/help/us/ysearch/slurp)"
    ),
    "Baidu Spider": (
        "Mozilla/5.0 (compatible; Baiduspider/2.0; "
        "+http://www.baidu.com/search/spider.html)"
    ),
    "YandexBot": (
        "Mozilla/5.0 (compatible; YandexBot/3.0; "
        "+http://yandex.com/bots)"
    ),
    "Yeti (Naver)": (
        "Mozilla/5.0 (compatible; Yeti/1.1; "
        "+http://naver.me/bot)"
    ),
    "SeznamBot": (
        "Mozilla/5.0 (compatible; SeznamBot/3.2; "
        "+http://napoveda.seznam.cz/seznambot-intro/)"
    ),
    "Sogou Spider": (
        "Sogou web spider/4.0 "
        "(+http://www.sogou.com/docs/help/webmasters.htm#07)"
    ),

    # Social media crawlers
    "Facebook External Hit": (
        "facebookexternalhit/1.1 "
        "(+http://www.facebook.com/externalhit_uatext.php)"
    ),
    "Twitterbot": "Twitterbot/1.0",
    "LinkedInBot": (
        "Mozilla/5.0 (compatible; LinkedInBot/1.0; "
        "+http://www.linkedin.com)"
    ),
    "Slackbot": "Slackbot 1.0 (+https://api.slack.com/robots)",
    "TelegramBot": "TelegramBot (like TwitterBot)",

    # Monitoring / SEO tools
    "AhrefsBot": (
        "Mozilla/5.0 (compatible; AhrefsBot/7.0; "
        "+http://ahrefs.com/robot/)"
    ),
    "SemrushBot": (
        "Mozilla/5.0 (compatible; SemrushBot/7~bl; "
        "+http://www.semrush.com/bot.html)"
    ),
    "Majestic-12": (
        "Mozilla/5.0 (compatible; MJ12bot/v1.4.8; "
        "http://www.majestic12.co.uk/bot.php?+)"
    ),
    "DotBot": (
        "Mozilla/5.0 (compatible; DotBot/1.1; "
        "http://www.opensiteexplorer.org/dotbot, help@moz.com)"
    ),

    # Browsers as control tests
    "Chrome (Windows)": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36"
    ),
    "Firefox (Windows)": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:122.0) "
        "Gecko/20100101 Firefox/122.0"
    ),
    "Safari (macOS)": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/605.1.15 (KHTML, like Gecko) "
        "Version/17.0 Safari/605.1.15"
    ),
    "Edge (Windows)": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36 Edg/122.0.0.0"
    ),
}


@dataclass
class TestResult:
    name: str
    status_code: int | None
    blocked: bool | None
    response_size: int | None
    final_url: str | None
    reason: str
    error: str | None = None


def normalize_url(url: str) -> str:
    parsed = urlparse(url)

    if not parsed.scheme:
        url = f"https://{url}"
        parsed = urlparse(url)

    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError(f"Ungültige URL: {url}")

    return url


def contains_block_indicator(response: requests.Response) -> str | None:
    content_type = response.headers.get("Content-Type", "").lower()

    if "text" not in content_type and "html" not in content_type:
        return None

    text = response.text.lower()

    for indicator in BLOCK_INDICATORS:
        if indicator in text:
            return indicator

    return None


def test_user_agent(
    session: requests.Session,
    url: str,
    name: str,
    user_agent: str,
    timeout: float,
) -> TestResult:
    headers = {
        "User-Agent": user_agent,
        "Accept": (
            "text/html,application/xhtml+xml,application/xml;q=0.9,"
            "*/*;q=0.8"
        ),
        "Accept-Language": "de-DE,de;q=0.9,en;q=0.8",
    }

    try:
        response = session.get(
            url,
            headers=headers,
            timeout=timeout,
            allow_redirects=True,
        )

        indicator = contains_block_indicator(response)
        status_blocked = response.status_code in BLOCK_STATUS_CODES
        blocked = status_blocked or indicator is not None

        if status_blocked:
            reason = f"HTTP {response.status_code}"
        elif indicator:
            reason = f'Inhalt enthält "{indicator}"'
        else:
            reason = "Kein offensichtlicher Block erkannt"

        return TestResult(
            name=name,
            status_code=response.status_code,
            blocked=blocked,
            response_size=len(response.content),
            final_url=response.url,
            reason=reason,
        )

    except requests.Timeout:
        return TestResult(
            name=name,
            status_code=None,
            blocked=None,
            response_size=None,
            final_url=None,
            reason="Timeout",
            error=f"Keine Antwort innerhalb von {timeout} Sekunden",
        )

    except requests.RequestException as exc:
        return TestResult(
            name=name,
            status_code=None,
            blocked=None,
            response_size=None,
            final_url=None,
            reason="Request fehlgeschlagen",
            error=str(exc),
        )


def print_result(result: TestResult) -> None:
    if result.error:
        print(
            f"{result.name:<24} "
            f"{'ERROR':<8} "
            f"{result.reason}: {result.error}"
        )
        return

    blocked = "JA" if result.blocked else "NEIN"

    print(
        f"{result.name:<24} "
        f"{result.status_code!s:<8} "
        f"{blocked:<10} "
        f"{result.response_size!s:<10} "
        f"{result.reason}"
    )


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Testet eine Website mit verschiedenen User-Agent-Strings."
        )
    )

    parser.add_argument(
        "url",
        help="Zu testende URL, zum Beispiel https://example.com",
    )

    parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT,
        help=f"Timeout pro Anfrage in Sekunden, Standard: {DEFAULT_TIMEOUT}",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_arguments()

    try:
        url = normalize_url(args.url)
    except ValueError as exc:
        raise SystemExit(exc) from exc

    print(f"\nTeste: {url}\n")
    print(
        f"{'User-Agent':<24} "
        f"{'Status':<8} "
        f"{'Blockiert':<10} "
        f"{'Bytes':<10} "
        f"Ergebnis"
    )
    print("-" * 95)

    with requests.Session() as session:
        for name, user_agent in USER_AGENTS.items():
            result = test_user_agent(
                session=session,
                url=url,
                name=name,
                user_agent=user_agent,
                timeout=args.timeout,
            )
            print_result(result)


if __name__ == "__main__":
    main()
