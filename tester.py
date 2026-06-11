import requests

# Website to test
url = "https://www.example.com/"


# Expanded list of user agents
user_agents = {
    # Search engines
    "Googlebot": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)",
    "Googlebot-Image": "Googlebot-Image/1.0",
    "Googlebot-Mobile": "Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 "
                        "(KHTML, like Gecko) Chrome/41.0.2272.96 Mobile Safari/537.36 (compatible; Googlebot/2.1; "
                        "+http://www.google.com/bot.html)",
    "Bingbot": "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)",
    "EcosiaBot": "Mozilla/5.0 (compatible; ecosia/2.0; +https://ecosia.org/bot)",
    "DuckDuckBot": "Mozilla/5.0 (compatible; DuckDuckBot/1.0; +http://duckduckgo.com/duckduckbot.html)",
    "Yahoo! Slurp": "Mozilla/5.0 (compatible; Yahoo! Slurp; http://help.yahoo.com/help/us/ysearch/slurp)",
    "Baidu Spider": "Mozilla/5.0 (compatible; Baiduspider/2.0; +http://www.baidu.com/search/spider.html)",
    "YandexBot": "Mozilla/5.0 (compatible; YandexBot/3.0; +http://yandex.com/bots)",
    "Yeti (Naver)": "Mozilla/5.0 (compatible; Yeti/1.1; +http://naver.me/bot)",
    "SeznamBot": "Mozilla/5.0 (compatible; SeznamBot/3.2; +http://napoveda.seznam.cz/seznambot-intro/)",
    "Sogou Spider": "Sogou web spider/4.0 (+http://www.sogou.com/docs/help/webmasters.htm#07)",

    # Social Media crawlers
    "Facebook External Hit": "facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)",
    "Twitterbot": "Twitterbot/1.0",
    "LinkedInBot": "Mozilla/5.0 (compatible; LinkedInBot/1.0; +http://www.linkedin.com)",
    "Slackbot": "Slackbot 1.0 (+https://api.slack.com/robots)",
    "TelegramBot": "TelegramBot (like TwitterBot)",

    # Monitoring / SEO tools
    "AhrefsBot": "Mozilla/5.0 (compatible; AhrefsBot/7.0; +http://ahrefs.com/robot/)",
    "SemrushBot": "Mozilla/5.0 (compatible; SemrushBot/7~bl; +http://www.semrush.com/bot.html)",
    "Majestic-12": "Mozilla/5.0 (compatible; MJ12bot/v1.4.8; http://www.majestic12.co.uk/bot.php?+)",
    "DotBot": "Mozilla/5.0 (compatible; DotBot/1.1; http://www.opensiteexplorer.org/dotbot, help@moz.com)",

    # Browsers (control tests)
    "Chrome (Windows)": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Firefox (Windows)": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:122.0) Gecko/20100101 Firefox/122.0",
    "Safari (macOS)": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                      "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15",
    "Edge (Windows)": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36 Edg/122.0.0.0",
}

# Test each user agent
for name, agent in user_agents.items():
    headers = {"User-Agent": agent}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        print(f"[{name}] - Status Code: {response.status_code}")
    except requests.RequestException as e:
        print(f"[{name}] - ERROR: {e}")
