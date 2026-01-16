from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open browser
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

# Open SHEIN landing page
driver.get(
    "https://my.shein.com/?language=en&siteuid=my"
)
driver.maximize_window()

# Wait for slider items to load
sliders = wait.until(
    EC.presence_of_all_elements_located(
        (By.CLASS_NAME, "category-recommend-dynamic__slide")
    )
)

print(f"Total sliders found: {len(sliders)}")

driver.quit()
