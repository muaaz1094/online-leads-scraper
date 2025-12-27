from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import os
import logging
from time import sleep
import random

# ---------------- CONFIG ---------------- #

OUTPUT_DIR = "output"
DELAY_BETWEEN_PAGES = (2, 4)  # random delay between 2-4 seconds
HEADLESS = True  # Set False to see the browser
SEARCH_TERM = "software"
LOCATION = "USA"
MAX_PAGES = 5  # Limit pages to scrape for demo/portfolio

# User agents to rotate
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:120.0) Gecko/20100101 Firefox/120.0",
]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------- FUNCTIONS ---------------- #

def init_driver():
    chrome_options = Options()
    if HEADLESS:
        chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument(f"user-agent={random.choice(USER_AGENTS)}")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    return driver

def scrape_leads(driver):
    leads = []
    for page in range(1, MAX_PAGES + 1):
        url = f"https://www.yellowpages.com/search?search_terms={SEARCH_TERM}&geo_location_terms={LOCATION}&page={page}"
        logging.info(f"Scraping page {page}: {url}")
        driver.get(url)
        sleep(random.uniform(*DELAY_BETWEEN_PAGES))

        # Grab all listings
        listings = driver.find_elements(By.CSS_SELECTOR, "div.result")
        if not listings:
            logging.info("No more listings found on this page.")
            break

        for item in listings:
            try:
                name = item.find_element(By.CSS_SELECTOR, "a.business-name span").text
            except:
                name = ""
            try:
                phone = item.find_element(By.CSS_SELECTOR, "div.phones.phone.primary").text
            except:
                phone = ""
            try:
                category = item.find_element(By.CSS_SELECTOR, "div.categories").text
            except:
                category = ""
            try:
                address = item.find_element(By.CSS_SELECTOR, "div.street-address").text
            except:
                address = ""

            leads.append({
                "Name": name,
                "Phone": phone,
                "Category": category,
                "Address": address
            })

    return leads

def save_data(leads):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df = pd.DataFrame(leads)

    csv_path = os.path.join(OUTPUT_DIR, "business_leads.csv")
    excel_path = os.path.join(OUTPUT_DIR, "business_leads.xlsx")

    df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    df.to_excel(excel_path, index=False)

    logging.info(f"Data saved to {csv_path} and {excel_path}")

def main():
    logging.info("Starting YellowPages business leads scraping...")
    driver = init_driver()
    try:
        leads = scrape_leads(driver)
        if leads:
            save_data(leads)
            logging.info(f"Total leads scraped: {len(leads)}")
        else:
            logging.warning("No leads scraped.")
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
