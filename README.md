Pulse Review Scraper
--------------------
A Python-based tool to collect SaaS product reviews from G2 and Capterra, filter them by date range, and export them as structured JSON.
If live reviews cannot be retrieved, the script falls back to sample data for demonstration.

Features
--------
1.Scrapes reviews from G2 and Capterra (where accessible)
2.Filters reviews by a given date range
3.Performs basic sentiment analysis (positive / neutral / negative) on review text
4.Exports results to a JSON file
5.Prints a short summary (counts and sentiment) to the terminal
6.Uses bundled sample reviews if no live data is available

Tech Stack
----------
Python 3.11+
requests - HTTP requests
beautifulsoup4 - HTML parsing
​textblob - simple sentiment analysis
Selenium -

Setup
-----

Clone or download the project
-----------------------------
git clone https://github.com/yourusername/pulse_review_scraper.git
cd pulse_review_scraper

Create and activate a virtual environment
-----------------------------------------
Windows:
--------
python -m venv venv
venv\Scripts\activate
macOS / Linux:
--------------
python -m venv venv
source venv/bin/activate
Install dependencies

If you have requirements.txt:
-----------------------------
pip install -r requirements.txt

If not, install manually:
-------------------------
pip install requests beautifulsoup4 textblob colorama
python -m textblob.download_corpora

Usage
-----
Basic example:
--------------
python main.py --company slack --source g2 --start_date 2024-06-01 --end_date 2024-12-31


Command-line arguments
----------------------
----------------------------------------------------------------------------|
Argument	  |   Description	                       | Example                |
----------------------------------------------------------------------------|
--company	  |   Company name to search reviews for | slack                  |
--source	  |   Review source: g2 or capterra	     | g2                     |
--start_date|	  Start of date range (YYYY-MM-DD)	 | 2024-06-01             |
--end_date	|   End of date range (YYYY-MM-DD)	   | 2024-12-31             |
--output	  |   (Optional) Output JSON path	       | output/reviews.json    |
-----------------------------------------------------------------------------
If --output is not provided, the script can default to output/reviews.json (depending on your implementation).

Example Output
--------------
Console
-------
Reviews fetched: 0
No live reviews found. Using sample data for demonstration.

Saved 3 reviews to output/reviews.json
Sentiment summary:
   Positive: 2
   Neutral : 0
   Negative: 1

JSON (output/reviews.json)
--------------------------
[
  {
    "source": "demo",
    "title": "Good experience",
    "review": "I love using this app, it’s fast and simple!",
    "date": "2024-07-10",
    "sentiment": "positive"
  },
  {
    "source": "demo",
    "title": "Terrible service",
    "review": "Support team was rude and unhelpful. Worst experience ever.",
    "date": "2024-08-12",
    "sentiment": "negative"
  },
  {
    "source": "demo",
    "title": "Okay overall",
    "review": "App is decent, but the UI could be better.",
    "date": "2024-09-05",
    "sentiment": "positive"
  }
]

Folder Structure
----------------
pulse_review_scraper/
│
├── main.py
├── scrapers/
│   ├── __init__.py
│   ├── g2_scraper.py
│   └── capterra_scraper.py
│
├── utils/
│   ├── __init__.py
│   └── helpers.py
│
├── output/
│   └── reviews.json         
└── README.md

-main.py - entry point, argument parsing, coordination of scrapers
-scrapers/g2_scraper.py - logic to fetch and parse G2 reviews
-scrapers/capterra_scraper.py - logic to fetch and parse Capterra reviews
-utils/helpers.py - shared utilities (date parsing, sentiment wrapper, JSON export, etc.)

Notes and Limitations
---------------------
-Some review pages are loaded dynamically and may block automated traffic, so a simple HTTP-based scraper may return zero live reviews.
​-In those cases, the script uses built-in sample reviews to demonstrate the full pipeline (filtering, sentiment, JSON export).
-For production use, tools like headless browsers (Selenium, Playwright) or specialized scraping APIs can be integrated, and all usage should comply with site terms and robots.txt.
​

Planned Improvements
--------------------
-Add a third SaaS review source (for example, TrustRadius)
-Improve sentiment analysis with more advanced NLP models
-Provide an optional web dashboard to visualize review trends

Author
------
Vijaya Ranjini
Email: vijayaranjini18@gmail.com
GitHub: meenusumi
