import os
from playwright.sync_api import sync_playwright
import pytest
from dotenv import load_dotenv

load_dotenv()

@pytest.fixture(scope="session")
def base_url():
    return os.getenv("baseUrl")

@pytest.fixture(scope="session")
def browser():
    headless = os.getenv("HEADLESS", "True").lower() in ("true")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        yield browser
        browser.close()
        
@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()