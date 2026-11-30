from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options

# TEST ACCOUNT
Email = "3btelemarketer@gmail.com"
Password = "3BTelemarketer123!"

# TEST DATA
SUBJECT = "Follow up Inquiry"

# CONFIG
HEADLESS = False

options = Options()

if HEADLESS:
    options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 60)
short_wait = WebDriverWait(driver, 10)

# OPEN WEBSITE
driver.get("https://sortrleaddistribution-client.onrender.com/")

try:
    # STEP 1: LOG IN
    email_login = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='email']"))
    )
    email_login.send_keys(Email)
    print("Email typed")

    password_login = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='password']"))
    )
    password_login.send_keys(Password)
    print("Password typed")

    submit = wait.until(
        EC.element_to_be_clickable((By.XPATH, '//button[normalize-space()="Log In"]'))
    )
    submit.click()

    success = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//*[normalize-space()='DASHBOARD']"))
    )
    print("Logged in")

    # STEP 2: GO TO LEADS
    lead_nav = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Leads']"))
    )
    lead_nav.click()
    driver.execute_script("document.body.style.zoom='75%' ")
    print("Redirected to Leads")
    
    # STEP 3: FIND EMAIL BUTTON
    email = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "svg[data-testid='AttachEmailIcon']")))
    print("Email Icon Found")
    
    #STEP 4: CLICK THE EMAIL BUTTON
    email.click()
    print("Email clicked")
    
    #STEP 5: ENTER SUBJECT AND TEXT
    dialouge = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".MuiGrid-root, .MuiGrid-container, .MuiGrid-spacing-xs-3")))
    
    print("dialouge found")
    
    subject = dialouge.find_element(By.CSS_SELECTOR, "[role='combobox']")
    
    subject.click()
    
    subject_options = short_wait.until(EC.visibility_of_element_located((By.XPATH, f"//li[@role='option'][normalize-space()='{SUBJECT}']")))
    
    print("option found")
    subject_options.click()
    
    sends = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Send']")))
    
    sends.click()
    
    wait.until(EC.visibility_of_element_located((By.XPATH, "//*[normalize-space()='Email sent successfully!']")))
    
    print()
    print("=" * 55)
    print("RESULT: PASSED - the email is sent to the recipient.")
    print("=" * 55)
    
except TimeoutException:
	 driver.save_screenshot("testing.png")
	 print("The element did not appear in time")
except Exception as error:
    print(error)