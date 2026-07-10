from playwright_with_python.pages import signup_page
from playwright_with_python.pages import account_info_page
from playwright_with_python.pages import home_page
from playwright_with_python.pages.home_page import *
import os
import logging
from playwright.sync_api import expect

logger = logging.getLogger(__name__)


def test_register_users(page):
    navigate_to_home_page(page)
    logger.info("Navigated to home page")
    
    signup_page.signup_user(page)
    expect(enter_account_information_heading(page)).to_be_visible(timeout=5000)
    logger.info("User registration attempted")
    
    account_info_page.account_information_details(page)
    try:
        expect(account_created_heading(page)).to_be_visible(timeout=5000)
        logger.info("Account created successfully")
    except AssertionError:
        logger.error("Account creation failed")
        raise
    
    account_info_page.continue_shopping(page)
    expect(home_link(page)).to_be_visible(timeout=5000)
    logger.info("Registration flow completed, user successfully navigated back to home page")
    
    home_page.logged_in_as_user_heading(page)
    logger.info("Verified user is logged in")

def delete_account_after_test(page):
    home_page.delete_account(page)
    expect(automation_excercise_heading(page)).to_be_visible(timeout=5000)
    logger.info("Deleted account after test completion")