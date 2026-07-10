from playwright_with_python.utils.locators import *
import os

def navigate_to_home_page(page):
    page.goto(os.getenv("baseUrl"))
    print("Navigated to home page")
    if not automation_exercise_logo(page).is_visible():
        print("Home page did not load correctly")
    
def verify_home_page(page):
    assert automation_exercise_logo(page).is_visible()
    
def logged_in_user_name(page):
    assert logged_in_as_user_heading(page).is_visible()
    
def delete_account(page):
    delete_account_button(page).click()
    assert account_deleted_text(page).is_visible()
    continue_button(page).click()