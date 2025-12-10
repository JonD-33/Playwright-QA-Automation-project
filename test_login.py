from playwright.sync_api import sync_playwright

def test_login_and_add_to_cart():
    # Opens Playwright and launches a new browser
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        # headless=False means we see the actual browser

        page = browser.new_page()
        # Creates a new browser tab/page

        page.goto("https://www.saucedemo.com/")
        # Navigates to the website

        page.fill("input[data-test='username']", "standard_user")
        # Enters a valid username into the username input

        page.fill("input[data-test='password']", "secret_sauce")
        # Enters the valid password

        page.click("input[data-test='login-button']")
        # Clicks login

        page.click("button[data-test='add-to-cart-sauce-labs-backpack']")
        # Adds product to the cart

        page.click(".shopping_cart_link")
        # Opens the shopping cart

        item_text = page.inner_text(".inventory_item_name")
        # Reads the name of the product inside the cart

        assert "Sauce Labs Backpack" in item_text
        # Asserts that the item added is correct

        page.screenshot(path="cart_screenshot.png")
        # Takes a screenshot for reporting

        browser.close()
        # Closes browser completely
