from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

# ===============================
# ⚙ Configure Chrome (Headless)
# ===============================
options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

url = "https://www.investing.com/economic-calendar/"
driver.get(url)

# Wait for the calendar table to load
wait = WebDriverWait(driver, 15)
wait.until(EC.presence_of_element_located((By.ID, "economicCalendarData")))

# Small wait to be sure table content loads dynamically
time.sleep(5)

# Find all event rows
rows = driver.find_elements(By.CSS_SELECTOR, "#economicCalendarData tr.js-event-item")

data = []

for row in rows:
    try:
        time_event = row.find_element(By.CLASS_NAME, "first").text.strip()
        currency = row.find_element(By.CLASS_NAME, "left").text.strip()
        event_name = row.find_element(By.CSS_SELECTOR, "td.event a").text.strip()
        
        previous = row.find_element(By.CLASS_NAME, "prev").text.strip()
        actual = row.find_element(By.CLASS_NAME, "act").text.strip()
        forecast = row.find_element(By.CLASS_NAME, "fore").text.strip()

        data.append({
            "Time": time_event,
            "Currency": currency,
            "Event": event_name,
            "Previous": previous,
            "Actual": actual,
            "Forecast": forecast
        })
    except Exception as e:
        # Sometimes rows can be empty or loading, just skip
        print(f"Skipped a row due to error: {e}")
        continue

# Close the browser
driver.quit()

# Save to CSV
df = pd.DataFrame(data)
df.to_csv("economic_calendar.csv", index=False)
print("Data saved to economic_calendar.csv")