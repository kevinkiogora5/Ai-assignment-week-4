# login_test_selenium.py
"""
Selenium automated test script for a login page.
Update URL, element locators (ids/xpaths) to match your app.
Requires: pip install selenium
Also requires a WebDriver executable (chromedriver matching Chrome version).
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time

# Configure driver (headless optional)
chrome_options = Options()
# chrome_options.add_argument("--headless")  # uncomment to run headless
driver_path = "/path/to/chromedriver"  # update accordingly

service = ChromeService(executable_path=driver_path)
driver = webdriver.Chrome(service=service, options=chrome_options)

def test_login_valid(url, username, password):
    driver.get(url)
    time.sleep(1)
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    # assert success by checking presence of dashboard element
    try:
        success_element = driver.find_element(By.ID, "dashboard")
        print("VALID LOGIN: PASSED")
        return True
    except:
        print("VALID LOGIN: FAILED")
        return False

def test_login_invalid(url, username, password):
    driver.get(url)
    time.sleep(1)
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()
    time.sleep(1)
    # assert failure by checking error message
    try:
        error = driver.find_element(By.ID, "error-message")
        print("INVALID LOGIN: PASSED (error shown)")
        return True
    except:
        print("INVALID LOGIN: FAILED (no error)")
        return False

if __name__ == "__main__":
    URL = "http://localhost:5000/login"  # replace
    # Run tests (you can loop and aggregate success rates)
    v = test_login_valid(URL, "correct_user", "correct_pass")
    iv = test_login_invalid(URL, "wrong_user", "wrong_pass")
    driver.quit()
    print("Results:", {"valid_passed": v, "invalid_passed": iv})
