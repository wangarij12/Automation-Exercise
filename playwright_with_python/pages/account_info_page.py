import os
from playwright_with_python.utils.locators import *
from playwright_with_python.utils.data_factory import generate_user
import logging
from faker import Faker

fake = Faker()
logger = logging.getLogger(__name__)


def account_information_details(page):
    user = generate_user()
    
    gender_mr_button(page).check()
    logger.info("Selected gender as Mr.")
    
    account_information_name_input(page).fill(user["first_name"])
    logger.info(f"Filled name: {user['first_name']}")
    
    account_information_password_input(page).fill(user["password"])
    logger.info("Filled password")
    
    account_information_day_select(page).select_option(str(fake.random_int(min=1, max=28)))
    logger.info("Selected day of birth")
    
    account_information_month_select(page).select_option(str(fake.random_int(min=1, max=12)))
    logger.info("Selected month of birth")
    
    account_information_year_select(page).select_option(str(fake.random_int(min=1950, max=2000)))
    logger.info("Selected year of birth")
    
    newsletter_checkbox(page).check()
    logger.info("Checked newsletter subscription")
    
    offers_checkbox(page).check()
    logger.info("Checked special offers subscription")
    
    account_information_first_name_input(page).fill(user["first_name"])
    logger.info(f"Filled first name: {user['first_name']}")
    
    account_information_last_name_input(page).fill(user["last_name"])
    logger.info(f"Filled last name: {user['last_name']}")
    
    account_information_address_input(page).fill(user["address"])
    logger.info(f"Filled address: {user['address']}")
    
    account_information_email_input(page).fill(user["email"])
    logger.info(f"Filled user email with {signup_email_input}")
    
    account_information_country_select(page).select_option('United States')
    logger.info("Selected country")
    
    account_information_state_input(page).fill(user["state"])
    logger.info(f"Filled state: {user['state']}")
    
    account_information_city_input(page).fill(user["city"])
    logger.info(f"Filled city: {user['city']}")
    
    account_information_zipcode_input(page).fill(user["zipcode"])
    logger.info(f"Filled zipcode: {user['zipcode']}")
    
    account_information_mobile_number_input(page).fill(user["phone_number"])
    logger.info(f"Filled mobile number: {user['phone_number']}")
    
    create_account_button(page).click()
    logger.info("Clicked create account button")
    
def continue_shopping(page):
    continue_button(page).click()
    logger.info("Clicked continue shopping button")
    
    
