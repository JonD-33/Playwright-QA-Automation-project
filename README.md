# Playwright UI Test: SauceDemo Login and Cart (Python)

An end-to-end UI test written in Python with Playwright and pytest. It signs in to the [SauceDemo](https://www.saucedemo.com/) practice store, adds a product to the cart, and checks that the right item is there.

## What the test does

`test_login.py` contains one test, `test_login_and_add_to_cart`, which:

1. Launches Chromium in headed mode, so you can watch it run
2. Opens https://www.saucedemo.com/
3. Signs in with the site's public demo account
4. Adds the **Sauce Labs Backpack** to the cart
5. Opens the cart and asserts that "Sauce Labs Backpack" is listed
6. Saves a screenshot of the cart as `cart_screenshot.png`
7. Closes the browser

Elements are found by their `data-test` attributes where the site provides them, which keeps the selectors stable when styling changes.

## Tech used

- Python 3
- [Playwright for Python](https://playwright.dev/python/) (sync API)
- [pytest](https://docs.pytest.org/)

## Getting started

```bash
git clone https://github.com/JonD-33/Playwright-QA-Automation-project.git
cd Playwright-QA-Automation-project

python -m pip install playwright pytest
python -m playwright install chromium
```

## Running the test

```bash
pytest -s
```

A Chromium window opens, runs the flow, and closes. When it finishes, `cart_screenshot.png` is in the folder you ran the command from.

## Test data

SauceDemo publishes its demo credentials on its own login page:

| Field | Value |
| --- | --- |
| Username | `standard_user` |
| Password | `secret_sauce` |

## Project structure

```
.
├── test_login.py   # the UI test
├── LICENSE.txt
└── README.md
```

## What this project demonstrates

- Driving a real browser with Playwright from Python
- Writing a pytest test with a clear assertion on the result
- Choosing stable `data-test` selectors
- Capturing a screenshot as test evidence

## License

MIT. See [LICENSE.txt](LICENSE.txt).
