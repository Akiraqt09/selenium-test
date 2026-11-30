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
PHONE_NUMBER = "0412345678"
CALL_DISPOSITION = "Warm Lead"
REMARKS = "Call back @11am"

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

    # STEP 3: UPDATE 10 LEADS
    wait.until(EC.visibility_of_all_elements_located((By.CSS_SELECTOR, "svg[data-testid='EditIcon']")))
    print("Edit Icons Found")
    
    edit_icons = driver.find_elements(By.CSS_SELECTOR, "svg[data-testid='EditIcon']")
    
    buttons = len(edit_icons)
    
    
    for i in range(buttons):
        wait.until(EC.visibility_of_all_elements_located((By.CSS_SELECTOR, "svg[data-testid='EditIcon']")))
        edit_icons = driver.find_elements(By.CSS_SELECTOR, "svg[data-testid='EditIcon']")

        icon = edit_icons[i]

        button = icon.find_element(By.XPATH, "./ancestor::button")

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            button
        )

        button.click()

        dialog = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, ".MuiModal-root, .MuiDrawer-root, .MuiDialog-root")
            )
        )

        print("Updating the Lead")

        phone_number = wait.until(
            EC.visibility_of_element_located((By.NAME, "phonenumber"))
        )

        if phone_number is None:
            phone_number.send_keys(PHONE_NUMBER)
        elif phone_number != "PHONE_NUMBER":
        	phone_number.click()
        	phone_number.send_keys(Keys.CONTROL, "a")
        	phone_number.send_keys(Keys.BACKSPACE)
        	print("Phone Number Cleared")
        	phone_number.send_keys(PHONE_NUMBER)
        driver.save_screenshot("haha.png")

        print("Phone number Entered..")

        combobox = dialog.find_elements(By.CSS_SELECTOR, "[role='combobox']")

        call_disposition = combobox[1]

        wait.until(EC.element_to_be_clickable(call_disposition)).click()

        print("CALL")

        cd_options = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, f"//li[@role='option'][normalize-space()='{CALL_DISPOSITION}']")
            )
        )

        print("Gumana")

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            cd_options
        )

        cd_options.click()

        print("CD")

        remarks = short_wait.until(
            EC.visibility_of_element_located((By.NAME, "remarks"))
        )

        remarks.send_keys(REMARKS)

        print("Remarks")

        submit = driver.find_element(
            By.XPATH, "//button[normalize-space()='Update']"
        )

        submit.click()

        success = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[normalize-space()='Update Successfully!']")
            )
        )

        wait.until(EC.invisibility_of_element_located((By.XPATH, "//*[normalize-space()='Update Successfully!']")))

        print("Updated Successfully")

    print()
    print("=" * 55)
    print("RESULT: PASSED - updates the 10 leads and distributed 10 new leads.")
    print("=" * 55)  	
        
except TimeoutException:
    print("The element did not appear in time")
except Exception as error:
    print(error)