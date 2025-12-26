import requests
from bs4 import BeautifulSoup
from datetime import datetime

def scrape_capterra(company, start_date, end_date):
    base_url = f"https://www.capterra.com/p/{company}/reviews/"
    page = 1
    reviews = []

    print(f"🔍 Fetching Capterra reviews for {company}...")

    while True:
        url = f"{base_url}?page={page}"
        resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        if resp.status_code != 200:
            break

        soup = BeautifulSoup(resp.text, "html.parser")
        cards = soup.find_all("div", {"class": "reviewCard"})
        if not cards:
            break

        for card in cards:
            title = card.find("h3").get_text(strip=True) if card.find("h3") else ""
            body = card.find("p").get_text(strip=True) if card.find("p") else ""
            date_tag = card.find("time")
            date = date_tag["datetime"] if date_tag else ""
            if not date:
                continue

            # convert and filter by date range
            try:
                d = datetime.strptime(date, "%Y-%m-%d")
            except:
                continue

            if d < datetime.strptime(start_date, "%Y-%m-%d") or d > datetime.strptime(end_date, "%Y-%m-%d"):
                continue

            reviews.append({
                "source": "Capterra",
                "title": title,
                "review": body,
                "date": date
            })

        print(f"✅ Page {page} - {len(cards)} reviews found")
        page += 1

    print(f"✨ Total {len(reviews)} reviews scraped from Capterra.")
    return reviews
