from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime
import time

def scrape_g2(company, start_date, end_date):
    base_url = f"https://www.g2.com/products/{company}/reviews"
    reviews = []

    # Setup Chrome in headless mode (no browser window)
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    print(f"🔍 Launching browser to fetch reviews for {company}...")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    driver.get(base_url)
    time.sleep(5)  # wait for reviews to load

    # Scroll to load more reviews
    for _ in range(3):  # scroll 3 times to load more pages
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(3)

    review_elements = driver.find_elements(By.CSS_SELECTOR, "article.review")

    for elem in review_elements:
        try:
            title = elem.find_element(By.TAG_NAME, "h3").text
        except:
            title = ""

        try:
            body = elem.find_element(By.CSS_SELECTOR, "p.review-body").text
        except:
            body = ""

        try:
            date_elem = elem.find_element(By.CSS_SELECTOR, "time")
            date = date_elem.get_attribute("datetime")
        except:
            date = ""

        if date:
            try:
                d = datetime.strptime(date, "%Y-%m-%d")
                if d < datetime.strptime(start_date, "%Y-%m-%d") or d > datetime.strptime(end_date, "%Y-%m-%d"):
                    continue
            except:
                pass

        if title or body:
            reviews.append({
                "source": "G2",
                "title": title,
                "review": body,
                "date": date
            })

    driver.quit()
    print(f" Total {len(reviews)} live reviews fetched from G2.")
    return reviews
