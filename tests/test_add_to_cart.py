from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from pages.home_page import HomePage


def test_add_to_cart():

    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        )
    )

    driver.maximize_window()

    home_page = HomePage(driver)

    # Open Website
    home_page.load()

    # Enter Password
    home_page.accept_password("AdNabuQA")

    # Search Product
    home_page.search_for_product("snowboard")

    # Open Product
    product_page = home_page.open_first_product()

    # Add To Cart
    product_page.add_to_cart()

    # Verify Cart Drawer
    assert product_page.verify_cart_drawer()

    print("Product added to cart successfully")

    driver.quit()