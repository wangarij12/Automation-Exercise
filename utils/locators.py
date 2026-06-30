#HOME PAGE
def automation_exercise_logo(page):
    return page.get_by_role('link', name='Website for automation')

def automation_excercise_heading(page):
    return page.get_by_role('heading', name='AutomationExercise')

def home_link(page):
    return page.get_by_role('link', name='Home')

#SIGNUP PAGE
def signup_login_link(page):
    return page.get_by_role('link', name='Signup / Login')

def signup_name_input(page):
    return page.get_by_role('textbox', name='Name')

def signup_email_input(page):
    return page.locator('form', has_text='Signup').get_by_role('textbox', name='Email Address')

def signup_button(page):
    return page.get_by_role('button', name='Signup')

def new_user_signup_heading(page):
    return page.get_by_role('heading', name='New User Signup!')

#ACCOUNT INFORMATION PAGE
def enter_account_information_heading(page):
    return page.get_by_text('Enter Account Information')

def gender_mr_button(page):
    return page.get_by_role('radio', name='Mr.')

def gender_mrs_button(page):
    return page.get_by_role('radio', name='Mrs.')

def account_information_name_input(page):
    return page.get_by_role('textbox', name = 'Name *', exact=True)

def account_information_password_input(page):
    return page.get_by_role('textbox', name = 'Password *')

def account_information_day_select(page):
    return page.locator('#days')

def account_information_month_select(page):
    return page.locator('#months')

def account_information_year_select(page):
    return page.locator('#years')

def newsletter_checkbox(page):
    return page.get_by_role('checkbox', name='Sign up for our newsletter!')

def offers_checkbox(page):
    return page.get_by_role('checkbox', name='Receive special offers from our partners!')

def account_information_first_name_input(page):
    return page.get_by_role('textbox', name = 'First name *')

def account_information_last_name_input(page):
    return page.get_by_role('textbox', name = 'Last name *')

def account_information_email_input(page):
    return page.locator('form').filter(has_text='Signup').get_by_placeholder('Email Address')

def account_information_address_input(page):
    return page.get_by_role('textbox', name = 'Address * (Street address, P.')

def account_information_country_select(page):
    return page.get_by_label('Country *')

def account_information_state_input(page):
    return page.get_by_role('textbox', name = 'State *')

def account_information_city_input(page):
    return page.get_by_role('textbox', name = 'City * Zipcode *')

def account_information_zipcode_input(page):
    return page.locator('#zipcode')

def account_information_mobile_number_input(page):
    return page.get_by_role('textbox', name = 'Mobile Number *')

def create_account_button(page):
    return page.get_by_role('button', name='Create Account')

def account_created_heading(page):
    return page.get_by_role('heading', name='Account Created!')

def continue_button(page):
    return page.get_by_role('link', name='Continue')

def logged_in_as_user_heading(page):
    return page.get_by_text('Logged in as {Name}')

def delete_account_button(page):
    return page.get_by_role('link', name='Delete Account')

def account_deleted_text(page):
    return page.get_by_text('Account Deleted!')




