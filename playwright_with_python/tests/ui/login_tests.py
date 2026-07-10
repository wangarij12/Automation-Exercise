import os

from playwright_with_python.pages import login_page
from playwright_with_python.pages import home_page
from playwright_with_python.pages import account_info_page
from playwright_with_python.pages.home_page import *
import logging
from playwright.sync_api import expect


logger = logging.getLogger(__name__)

def test_login_with_valid_credentials(page):
    home_page.navigate_to_home_page(page)
    logger.info("Navigated to home page")
    
    account_info_page.account_information_details(page)
    email = account_information_email_input(page).input_value()
    password = account_information_password_input(page).input_value()
    logger.info("Account information details filled")
    
    