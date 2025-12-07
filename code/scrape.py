import os
import time
import requests
from bs4 import BeautifulSoup
import pandas as pd

ARTICLES = [
    {"source": "irish_rover", "url": "https://irishrover.net/2025/11/where-does-all-the-money-go/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/11/strand-research-platform-elicits-continued-success-and-goals-of-expansion"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/12/how-environmental-threats-shape-political-division"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/11/heritages-fuentes-fallout-reaches-campus/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/12/i-don-t-think-consensus-means-what-you-think-it-means"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/11/poll-trump-loses-favor-among-nd-student-body/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/12/smc-needs-tpusa"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/11/notre-dame-worried-about-new-yorks-new-mayor/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/11/government-gloom-look-local"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/11/democrats-sweep-in-tuesdays-major-elections/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/11/patel-private-jets-and-public-scrutiny"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/10/college-republicans-democrats-clash-in-campus-debate/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/11/an-era-of-consensus-hold-for-graphic"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/10/director-of-nd-democracy-institute-criticizes-trumps-university-compact/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/11/the-dangers-of-dehumanization"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/10/faculty-decry-trump-h-1b-visa-changes/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/11/donald-the-duck"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/10/kimmel-cancellation-sparks-free-speech-debates/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/11/living-79-miles-from-an-ice-detention-center-should-scare-you"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/09/trump-cracks-down-on-crime/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/11/the-intellectual-life-is-irreducibly-communal-a-response-with-gratitude"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/09/why-should-they-respect-him-students-react-to-charlie-kirk-assassination/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/11/you-are-en-titled-to-nothing"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/09/amy-coney-barrett-visits-notre-dame/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/11/jd-vance-is-a-role-model-for-political-dialogue"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/04/usccb-terminates-contracts-with-federal-government/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/11/is-communism-the-new-c-word"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/04/former-un-ambassador-discusses-trump/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/10/breaking-news-civility-isn-t-dead-yet"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/04/trump-judges-feud-over-immigration-jurisdiction/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/10/dinner-in-canada-the-troops-in-chicago"},
    {"source": "irish_rover", "url": "https://irishrover.net/2025/03/notre-dame-investigated-for-alleged-race-based-discrimination/"},
    {"source": "observer", "url": "https://www.ndsmcobserver.com/article/2025/09/mmmhoxfbka3d"},
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    )
}


def extract_title(soup: BeautifulSoup) -> str | None:
    h1 = soup.find("h1")
    if h1:
        return h1.get_text(strip=True)
    title_tag = soup.find("title")
    return title_tag.get_text(strip=True) if title_tag else None


def extract_date(soup: BeautifulSoup) -> str | None:
    time_tag = soup.find("time")
    if time_tag and time_tag.get_text(strip=True):
        return time_tag.get_text(strip=True)

    meta_date = soup.find("meta", {"property": "article:published_time"}) or soup.find(
        "meta", {"name": "pubdate"}
    )
    if meta_date and meta_date.get("content"):
        return meta_date["content"]

    return None


def extract_text(soup: BeautifulSoup) -> str | None:
    article = soup.find("article")
    if not article:
        for cls in ["entry-content", "post-content", "story", "article-body"]:
            article = soup.find("div", class_=cls)
            if article:
                break

    if not article:
        paras = [p.get_text(" ", strip=True) for p in soup.find_all("p")]
        return " ".join(paras) if paras else None

    paras = [p.get_text(" ", strip=True) for p in article.find_all("p")]
    return " ".join(paras) if paras else None


def scrape_article(entry: dict) -> dict:
    url = entry["url"]
    source = entry["source"]
    print(f"Scraping {source}: {url}")
    try:
        resp = requests.get(url, headers=HEADERS, timeout=15)
        resp.raise_for_status()
    except Exception as e:
        print(f"  request failed: {e}")
        return {
            "source": source,
            "url": url,
            "title": None,
            "date": None,
            "text_raw": None,
        }

    soup = BeautifulSoup(resp.text, "html.parser")

    title = extract_title(soup)
    date = extract_date(soup)
    text = extract_text(soup)

    if not text:
        print("  not done")

    return {
        "source": source,
        "url": url,
        "title": title,
        "date": date,
        "text_raw": text,
    }


def main():
    records = []
    for entry in ARTICLES:
        rec = scrape_article(entry)
        records.append(rec)
        time.sleep(1.0)

    df = pd.DataFrame(records)
    os.makedirs("data/raw", exist_ok=True)
    out_path = os.path.join("data", "raw", "articles_raw.csv")
    df.to_csv(out_path, index=False)
    print(f"\nSaved {len(df)} rows to {out_path}")


if __name__ == "__main__":
    main()
