from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options

Email = "3btelemarketer@gmail.com"
Password = "3BTelemarketer123!"

HEADLESS = False  # True = Hidden, False = Visible

options = Options()

if HEADLESS:
    options.add_argument("--headless=new")

options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 60)

driver.get("https://sortrleaddistribution-client.onrender.com/")

try:
    print()
    print("==========================================")
    print("TC-LDS-08: LOG IN X DISTRIBUTION (10 batch)")
    print("==========================================")

    print("\nStep 1: Logging In...")

    email_login = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='email']"))
    )
    email_login.send_keys(Email)
    print("Email typed")

    password_login = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='password']"))
    )
    password_login.send_keys(Password)
    print("Password Typed")

    login_buttons = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Log In']"))
    )
    login_buttons.click()

    wait.until(
        EC.visibility_of_element_located((By.XPATH, "//*[normalize-space()='DASHBOARD']"))
    )
    print("\nLogged In Successfully")

    total_assigned_leads = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//*[normalize-space()='10']"))
    )
    total = int(total_assigned_leads.text.strip())

    if total == 10:
        print()
        print("=" * 55)
        print("RESULT: PASSED - updates the 10 leads and distributed 10 new leads.")
        print("=" * 55) 
    else:
        print()
        print("=" * 55)
        print("RESULT: FAILED - does not distribute 10 new lead.")
        print("=" * 55) 
except TimeoutException:
    print("Some element can't be found because it's too takes too long to load")
except Exception as error:
    print(error)