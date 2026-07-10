import os
from playwright_with_python.utils.locators import *
from playwright.sync_api import expect

def navigate_to_login_page(page):
    page.goto(os.getenv("baseUrl"))
    signup_login_link(page).wait_for(state="visible").click()
    expect(signup_name_input(page)).to_be_visible(timeout=5000)
    print("Navigated to login page")