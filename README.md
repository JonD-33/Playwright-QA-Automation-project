Playwright UI Automation project

This project is a simple UI automation test I created using Python, Playwright, and Pytest. The test opens the SauceDemo website, signs in with the demo credentials they provide, adds an item to the cart, checks that the correct item is present, takes a screenshot, and closes the browser. I built this as a beginner QA automation example.

What this project uses

Python 3
Playwright
Pytest

Step by step: how I set it up
Step 1: Install the Python packages

I opened Command Prompt on my Windows computer.
I installed the required packages using the following command: pip install playwright pytest
After that finished, I ran playwright install so that Playwright could download the browsers it needs.

Step 2: Save the project files

I created a folder for the project on my Desktop called playwright-qa-tests.
Inside that folder I saved my test file as test_login.py.
I also saved this README in the same folder as README.md.

Step 3: Run the test

I opened Command Prompt again.
I navigated into the project folder using: cd %HOMEPATH%\Desktop\playwright-qa-tests
Once I was in that folder, I ran the test using: pytest -s
A real browser opened, performed the login, added the backpack item to the cart, opened the cart page, checked that the correct item text was present, took a screenshot named cart_screenshot.png, and then closed the browser. The screenshot is saved in the same folder.

Website under test

I am using the public demo website https://www.saucedemo.com/

The credentials provided by the site are:
Username: standard_user
Password: secret_sauce

Why I built this

I made this project to practice modern UI automation using Playwright and Pytest. It gives me a clean starting point to build more tests, try different automation approaches, and later run this in continuous integration using GitHub Actions.