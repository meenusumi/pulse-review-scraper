import argparse
from scrapers.g2_scraper import scrape_g2
from scrapers.capterra_scraper import scrape_capterra
from utils.helpers import save_to_json, analyze_sentiment

def main():
    parser = argparse.ArgumentParser(description="Scrape product reviews from G2 or Capterra.")
    parser.add_argument("--company", required=True, help="Company name to search reviews for")
    parser.add_argument("--source", required=True, choices=["g2", "capterra"], help="Review source")
    parser.add_argument("--start_date", required=True, help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end_date", required=True, help="End date (YYYY-MM-DD)")
    parser.add_argument("--output", default="output/reviews.json", help="Output JSON path")

    args = parser.parse_args()

    # --- choose scraper ---
    if args.source == "g2":
        reviews = scrape_g2(args.company, args.start_date, args.end_date)
    else:
        reviews = scrape_capterra(args.company, args.start_date, args.end_date)

    print("Reviews fetched:", len(reviews))

    # --- if no reviews found, add some sample ones for demo ---
    if len(reviews) == 0:
        print("⚠️ No live reviews found. Using sample data for demonstration.")
        reviews = [
            {"source": "demo", "title": "Good experience", "review": "I love using this app, it’s fast and simple!", "date": "2024-07-10"},
            {"source": "demo", "title": "Terrible service", "review": "Support team was rude and unhelpful. Worst experience ever.", "date": "2024-08-12"},
            {"source": "demo", "title": "Okay overall", "review": "App is decent, but the UI could be better.", "date": "2024-09-05"},
        ]


    # --- sentiment analysis ---
    positive = negative = neutral = 0
    for review in reviews:
        sentiment = analyze_sentiment(review.get("review", ""))
        review["sentiment"] = sentiment
        if sentiment == "positive":
            positive += 1
        elif sentiment == "negative":
            negative += 1
        else:
            neutral += 1

    # --- save output ---
    save_to_json(reviews, args.output)

    print(f"\n✅ Saved {len(reviews)} reviews to {args.output}")
    print("📊 Sentiment Summary:")
    print(f"   Positive: {positive}")
    print(f"   Neutral : {neutral}")
    print(f"   Negative: {negative}")

if __name__ == "__main__":
    main()
