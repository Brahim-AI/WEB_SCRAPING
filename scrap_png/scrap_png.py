import time
import requests
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# --- Chrome setup ---
chrome_options = Options()
chrome_options.add_argument("--headless")  # no browser window
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=chrome_options
)

# --- Config ---
BASE_URL = "https://unsplash.com/fr/s/photos/laptop?page="
OUTPUT_DIR = "unsplash_laptops"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- Loop through multiple pages ---
for page in range(1, 6):  # scrape first 5 pages (change as needed)
    print(f"\n🌀 Scraping page {page}...")
    url = f"{BASE_URL}{page}"
    driver.get(url)
    time.sleep(3)  # wait for images to load

    img_elements = driver.find_elements("tag name", "img")

    count = 0
    for img in img_elements:
        src = img.get_attribute("src")
        if src and "images.unsplash.com" in src:
            count += 1
            filename = os.path.join(OUTPUT_DIR, f"page{page}_img{count}.jpg")
            try:
                img_data = requests.get(src).content
                with open(filename, "wb") as f:
                    f.write(img_data)
                print(f"✅ Saved {filename}")
            except Exception as e:
                print(f"⚠️ Error downloading image: {e}")

print("\n🎉 Scraping finished!")
driver.quit()
