# Shopify Add To Cart test suite

This repository contains a Python Selenium automation test implemented with the Page Object Model for the Shopify store at https://adnabuteststore.myshopify.com.

## Structure

- `pages/home_page.py` - page object for homepage interactions, password handling, and search.
- `pages/product_page.py` - page object for product details interaction and cart drawer validation.
- `tests/test_add_to_cart.py` - pytest scenario that searches for a product, opens the first product, adds it to the cart, and verifies the cart drawer.

## Requirements

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the test

```bash
python -m pytest tests/test_add_to_cart.py -s

## Run in headed mode

This project runs Chrome in headed mode by default. Simply execute:

```bash
python -m pytest tests/test_add_to_cart.py -s
```

To run in headless mode instead, set the environment variable:

```bash
set HEADLESS=true
python -m pytest tests/test_add_to_cart.py
```

## Notes

- The test uses explicit waits only and avoids `time.sleep()`.
- `webdriver-manager` downloads the correct ChromeDriver automatically.
- The test launches Chrome in headed mode by default.
- Set `HEADLESS=true` to run in headless mode instead.
- The test handles the Shopify password page if it appears.
