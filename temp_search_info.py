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
    driver.get('https://adnabuteststore.myshopify.com/search?q=snowboard')
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'body')))
    links = driver.find_elements(By.CSS_SELECTOR, 'a[href*="/products/"]')
    print('found', len(links), 'links')
    for i, link in enumerate(links[:20], start=1):
        print(i, 'visible=', link.is_displayed(), 'text=', repr(link.text[:80]), 'href=', link.get_attribute('href'))
    print('current url', driver.current_url)
    print('title', driver.title)
    # print outer HTML of first visible link
    for link in links:
        if link.is_displayed():
            print('first visible outerHTML=', link.get_attribute('outerHTML')[:500])
            break
finally:
    driver.quit()
