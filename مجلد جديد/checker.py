import os
import time
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# إعدادات المتصفح
options = Options()
options.add_argument('--headless=new') 
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--disable-gpu')
options.add_argument('--window-size=1920,1080')
options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
options.add_argument('--disable-blink-features=AutomationControlled')
options.add_experimental_option('excludeSwitches', ['enable-automation'])
options.add_argument('--disable-features=VizDisplayCompositor')

input_file = r'C:\Users\hp\Desktop\مجلد جديد\emails.txt'
success_file = r'C:\Users\hp\Desktop\مجلد جديد\success.txt'
failed_file = r'C:\Users\hp\Desktop\مجلد جديد\failed.txt'
login_url = 'https://accounts.google.com/v3/signin/identifier?flowName=GlifWebSignIn&flowEntry=ServiceLogin'

# تعريف أكواد الألوان ANSI
GREEN = '\033[92m'
RED = '\033[91m'
RESET = '\033[0m'

def clear_cookies_and_refresh(driver):
    try:
        driver.delete_all_cookies()
        driver.refresh()
        time.sleep(random.uniform(2, 3))
    except Exception:
        pass

def check_emails():
    if not os.path.exists(input_file):
        print(f"الخطأ: ملف {input_file} غير موجود.")
        return

    with open(input_file, 'r', encoding='utf-8') as f:
        emails = [line.strip() for line in f if line.strip()]

    if not emails:
        print("لم يتم العثور على أي إيميل في الملف.")
        return

    print(f"بدأ فحص {len(emails)} إيميل...")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    try:
        driver.get(login_url)
        time.sleep(random.uniform(2, 4))

        with open(success_file, 'w', encoding='utf-8') as success_log, \
             open(failed_file, 'w', encoding='utf-8') as failed_log:

            for index, email in enumerate(emails):
                try:
                    print(f"\n[{index + 1}/{len(emails)}] جاري فحص: {email}")
                    
                    driver.delete_all_cookies()
                    driver.refresh()
                    time.sleep(2)
                    
                    identifier_input = WebDriverWait(driver, 15).until(
                        EC.element_to_be_clickable((By.ID, "identifierId"))
                    )
                    
                    driver.execute_script("arguments[0].value = '';", identifier_input)
                    identifier_input.send_keys(email)
                    
                    time.sleep(random.uniform(1, 2))
                    
                    next_button = WebDriverWait(driver, 10).until(
                        EC.element_to_be_clickable((By.ID, "identifierNext")) or 
                        EC.element_to_be_clickable((By.CSS_SELECTOR, "button[jsname='identifierNext']"))
                    )
                    next_button.click()
                    
                    time.sleep(random.uniform(2, 4))
                    
                    page_text = driver.page_source
                    
                    is_valid = True
                    reason = "Success"

                    error_keywords = [
                        "تعذّر العثور على هذا الحساب",
                        "Couldn't find your Google Account",
                        "Try another email",
                        "البريد الإلكتروني غير صحيح"
                    ]

                    is_error = False
                    for keyword in error_keywords:
                        if keyword in page_text:
                            is_error = True
                            reason = "Error: Account Not Found"
                            break
                    
                    if is_error:
                        is_valid = False

                    if is_valid:
                        print(f"{GREEN}✓ [صحيح] {email} | {reason}{RESET}")
                        success_log.write(email + '\n')
                        success_log.flush()
                    else:
                        print(f"{RED}✗ [خاطئ] {email} | {reason}{RESET}")
                        failed_log.write(email + '\n')
                        failed_log.flush()
                    
                    clear_cookies_and_refresh(driver)

                except Exception as e:
                    print(f"[خطأ في] {email} - {str(e)}")
                    failed_log.write(email + '\n')
                    failed_log.flush()
                    try:
                        clear_cookies_and_refresh(driver)
                    except:
                        pass

    except Exception as e:
        print(f"خطأ عام: {e}")
    finally:
        driver.quit()
        print("\n--- انتهى الفحص ---")

if __name__ == "__main__":
    check_emails()
