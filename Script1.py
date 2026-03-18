from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager
import time

# Set up Chrome options for headless mode
options = Options()
options.add_argument("--headless")

# Initialize the Chrome driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Go to the dropdowns practise page
driver.get("https://rahulshettyacademy.com/dropdownsPractise")

# Select from Delhi
from_select = Select(driver.find_element(By.ID, "ctl00_mainContent_ddl_originStation1"))
from_select.select_by_visible_text("Delhi (DEL)")

# Select to Mumbai
to_select = Select(driver.find_element(By.ID, "ctl00_mainContent_ddl_destinationStation1"))
to_select.select_by_visible_text("Mumbai (BOM)")

# Click Find Flights
book_button = driver.find_element(By.ID, "ctl00_mainContent_btn_FindFlights")
book_button.click()

# Wait
time.sleep(5)

# Close
driver.quit()

print("Flight search from Delhi to Mumbai completed!")