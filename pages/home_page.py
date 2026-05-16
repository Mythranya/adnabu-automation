from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.product_page import ProductPage


class HomePage:

    URL = "https://adnabu-store-assignment1.myshopify.com"

    PASSWORD_INPUT = (
        By.NAME,
        "password"
    )

    ENTER_BUTTON = (
        By.XPATH,
        "//button[@type='submit']"
    )

    SEARCH_BOX = (
        By.NAME,
        "q"
    )

    FIRST_PRODUCT = (
        By.XPATH,
        "//a[@id='CardLink--7801364480090']"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def load(self):
        self.driver.get(self.URL)

    def accept_password(self, password):

        password_field = self.wait.until(
            EC.visibility_of_element_located(
                self.PASSWORD_INPUT
            )
        )

        password_field.send_keys(password)

        enter_button = self.wait.until(
            EC.element_to_be_clickable(
                self.ENTER_BUTTON
            )
        )

        enter_button.click()

    def search_for_product(self, product_name):

        try:
            search_icon = self.wait.until(
                EC.element_to_be_clickable(
                    (
                        By.CSS_SELECTOR,
                        "summary.header__icon--search"
                    )
                )
            )

            search_icon.click()

        except:
            pass

        search_box = self.wait.until(
            EC.visibility_of_element_located(
                self.SEARCH_BOX
            )
        )

        search_box.send_keys(product_name)
        search_box.send_keys(Keys.ENTER)

    def open_first_product(self):

        product = self.wait.until(
            EC.element_to_be_clickable(
                self.FIRST_PRODUCT
            )
        )

        product.click()

        return ProductPage(self.driver)