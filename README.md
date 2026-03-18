# Selenium Project

This is a basic Selenium project for web automation testing.

## Setup

1. Ensure Python is installed (version 3.6+ recommended).
2. Install dependencies: `pip install -r requirements.txt`
3. Run the test: `python main.py`

## What it does

The script opens Chrome, navigates to Google, searches for "Hello, Selenium!", and closes the browser.

## Notes

- `webdriver-manager` automatically downloads the ChromeDriver.
- Make sure Chrome browser is installed.
- For headless mode, modify `main.py` to add options like `options.add_argument("--headless")`.