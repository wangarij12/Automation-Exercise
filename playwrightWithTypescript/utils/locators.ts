import type {Page} from '@playwright/test'

// Landing Page
export const SignupLoginButton = (page: Page) => page.getByRole('link', { name: ' Signup / Login' })

export const userName = (page: Page) => page.getByRole('textbox', { name: 'Name' })

export const emailAddress = (page: Page) => page.locator('form').filter({ hasText: 'Signup' }).getByPlaceholder('Email Address')

export const signupButton = (page: Page) => page.getByRole('button', { name: 'Signup' })


// Sign up Page
export const mrRadioButton =  (page: Page) => page.getByRole('radio', { name: 'Mr.' })

export const userPassword = (page: Page) => page.getByRole('textbox', { name: 'Password *' })

export const daysOption = (page: Page) => page.locator('#days')

export const monthsOption = (page: Page) => page.locator('#months')

export const yearsOption = (page: Page) => page.locator('#years')

export const firstName = (page: Page) => page.getByRole('textbox', { name: 'First name *' })

export const lastName = (page: Page) => page.getByRole('textbox', { name: 'Last name *' })

export const streetAddress = (page: Page) => page.getByRole('textbox', { name: 'Address * (Street address, P.' })

export const state = (page: Page) => page.getByRole('textbox', { name: 'State *' })

export const cityZipcode = (page: Page) => page.getByRole('textbox', { name: 'City * Zipcode *' })

export const zipcode = (page: Page) => page.locator('#zipcode').click();

export const modbileNumber = (page: Page) => page.getByRole('textbox', { name: 'Mobile Number *' })

export const createAccountButton = (page: Page) => page.getByRole('button', { name: 'Create Account' })

// Account Created Page
export const accountCreatedHeading = (page: Page) => page.getByText('Account Created!')

export const continueButton = (page: Page) => page.getByRole('link', { name: 'Continue' })

// Home Page
export const logoutButton = (page: Page) => page.getByRole('link', { name: ' Logout' }).click();