from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = Options()
options.add_argument('--headless=new')
options.add_argument('--disable-gpu')
options.add_argument('--no-sandbox')
options.add_argument('--window-size=1920,1080')

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
try:
    driver.get('https://adnabuteststore.myshopify.com')
    print('title', driver.title)
    print('url', driver.current_url)
    password_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="password"], input#password')
    print('password inputs', len(password_inputs))
    for i, inp in enumerate(password_inputs, start=1):
        print('pw', i, inp.get_attribute('outerHTML')[:300])
    search_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[name="q"], input[type="search"], input[placeholder*="Search"], input[id*="search"], input[class*="search"]')
    print('search inputs', len(search_inputs))
    for i, inp in enumerate(search_inputs, start=1):
        print('search', i, inp.get_attribute('outerHTML')[:300])
    forms = driver.find_elements(By.TAG_NAME, 'form')
    print('form count', len(forms))
    for i, form in enumerate(forms[:5], start=1):
        print('form', i, form.get_attribute('outerHTML')[:500])
finally:
    driver.quit()
