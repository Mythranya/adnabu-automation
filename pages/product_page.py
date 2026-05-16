from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductPage:

    ADD_TO_CART_BUTTON = (
        By.NAME,
        "add"
    )

    CART_DRAWER = (
        By.CLASS_NAME,
        "drawer"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def add_to_cart(self):

        add_to_cart_button = self.wait.until(
            EC.element_to_be_clickable(
                self.ADD_TO_CART_BUTTON
            )
        )

        add_to_cart_button.click()

        
    def verify_cart_drawer(self):

        cart_drawer = self.wait.until(
        EC.visibility_of_element_located(self.CART_DRAWER)
        )

        return cart_drawer.is_displayed()
