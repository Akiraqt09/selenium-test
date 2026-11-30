from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options

# TEST ACCOUNT
Email = "3bteamleader@gmail.com"
Password = "3BTeamLeader123!"

# TEST DATA
FULL_NAME = "3B Telemarker"
EMAIL = "3btelemarketer@gmail.com"
PASSWORD = "3BTelemarketer123!"
ROLE = "Telemarketer"

# Config Chrome
HEADLESS = False

options = Options()

if HEADLESS:
    options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--window-size=1920, 1080")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 60)
# OPEN WEBSITE
driver.get("https://sortrleaddistribution-client.onrender.com/")

try:
    # STEP 1: LOG IN AS TEAM LEAD
    print()
    print("==========================================")
    print("TC-LDS-17: ADD USER")
    print("==========================================")
    email_login = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='email']"))
    )
    email_login.send_keys(Email)
    print("Email typed..")

    password_login = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='password']"))
    )
    password_login.send_keys(Password)
    print("Password typed..")

    login_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Log In']"))
    )
    login_button.click()

    logged = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//*[normalize-space()='DASHBOARD']"))
    )
    print("Log in successfully")

    # STEP 2: GO TO ADD NEW USERS
    add_user = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//a[normalize-space()='Add New User']"))
    )
    add_user.click()
    print("Redirected to Add new user dashboard..")

    # STEP 3: ENTER CREDENTIALS
    full_name = wait.until(
        EC.visibility_of_element_located((By.NAME, "fullName"))
    )
    full_name.send_keys(FULL_NAME)
    print("Full name entered: ", FULL_NAME)

    email_user = wait.until(
        EC.visibility_of_element_located((By.NAME, "email"))
    )
    email_user.send_keys(EMAIL)
    print("Email entered: ", EMAIL)

    password_user = wait.until(
        EC.visibility_of_element_located((By.NAME, "password"))
    )
    password_user.send_keys(PASSWORD)
    print("Password entered: ", PASSWORD)

    role = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "[role='combobox']"))
    )
    role.click()

    role_option = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, f"li[role='option'][data-value='{ROLE}']"))
    )
    role_option.click()
    print("Role selected..")

    # STEP 4: CLICK ADD NEW USER
    submit = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Add New User']"))
    )
    submit.click()
    print("Submitted")

    # STEP 5: WAIT FOR THE SUCCESS MESSAGE
    success = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//*[normalize-space()='New User Added Successfully!']"))
    )

    if success:
        print()
        print("=" * 55)
        print("RESULT: PASSED - added new user.")
        print("=" * 55) 
    else:
        print()
        print("=" * 55)
        print("RESULT: FAILED - does not add the user.")
        print("=" * 55) 


except TimeoutException:
    print("Tagal kasi mag load e")
except Exception as error:
    print(error)
