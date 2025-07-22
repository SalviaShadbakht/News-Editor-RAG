# scripts/ scrabe_cbc_policy.py

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.expected_conditions import visibility_of
from selenium.common.exceptions import StaleElementReferenceException
import os
import time


options = Options()
options.add_argument("--headless")  # run in background
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

url = "https://cbc.radio-canada.ca/en/vision/governance/journalistic-standards-and-practices"
driver.get(url)

os.makedirs("data/raw/policy", exist_ok=True)

# Wait for policy blocks to load
WebDriverWait(driver, 10).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "policy-group-details .policies-container"))
)

idx = 0
while True:
    all_items = driver.find_elements(By.CSS_SELECTOR, "policy-group-details .policies-container")
    time.sleep(1.5)
    # Filter visible and non-empty
    policy_items = [
        item for item in all_items
        if item.is_displayed() and item.find_element(By.CLASS_NAME, "policy-title").text.strip()
    ]
    time.sleep(1.5)

    if idx >= len(policy_items):
        break  # no more items

    item = policy_items[idx]
    try:
        # Extract title and process as usual
        title = item.find_element(By.CLASS_NAME, "policy-title").text.strip()
        print(f"\nProcessing {idx + 1}: {title}")
        time.sleep(1.5)

        # Extract <a> tag inside item (using CSS selector relative to item)
        # Click the item to open the policy content page

        WebDriverWait(item, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "td.policy-icon > a"))
        )
        time.sleep(1.5)
        link_element = item.find_element(By.CSS_SELECTOR, "td.policy-icon > a")
        time.sleep(1.5)

        driver.execute_script("arguments[0].scrollIntoView(true);", link_element)
        time.sleep(0.5)
        time.sleep(0.5)
        try:
            link_element.click()
            time.sleep(1.5)
        except StaleElementReferenceException:
            link_element = item.find_element(By.CSS_SELECTOR, "td.policy-icon > a")
            link_element.click()

        # Find all panel sections
        panels = driver.find_elements(By.CSS_SELECTOR, "div.panel.panel-default.ng-star-inserted")
        time.sleep(1.5)

        all_content = []

        # Loop through each panel
        for panel in panels:
            paragraphs = panel.find_elements(By.CSS_SELECTOR, "div.panel-body p")
            time.sleep(1.5)
            texts = []
            for p in paragraphs:
                raw_text = driver.execute_script("return arguments[0].textContent;", p)
                time.sleep(1.5)
                if raw_text and raw_text.strip():
                    texts.append(raw_text.strip())
            text = "\n\n".join(texts)
            if text:
                all_content.append(text)

        # Combine and save content
        content = "\n\n".join(all_content)

        # Save content to file
        filename = f"data/raw/policy/policy_{idx:02d}_{title.replace(' ', '_')}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)

        print(f"Saved content to {filename}")

        driver.back()

        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "td.policy-icon > a"))
        )
        time.sleep(1.5)
        idx += 1

    except Exception as e:
        print(f"Failed to process {title}: {e}")
        idx += 1

driver.quit()