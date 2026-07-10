from playwright_with_python.utils.locators import *
import os
from playwright.sync_api import expect
from playwright_with_python.utils.data_factory import generate_user

def signup_user(page):
    user = generate_user()
    
    signup_login_link(page).click()
    expect(new_user_signup_heading(page)).to_be_visible(timeout=5000)
    
    signup_name_input(page).fill(user["first_name"])
    signup_email_input(page).fill(user["email"])
    signup_button(page).click()