import { test } from '@playwright/test';
import { SignupPage } from '../../pages/signupPage';

test('sign up with POM using faker-generated data', async ({ page }) => {
  const signupPage = new SignupPage(page);
  const fakerModule: any = await import('@faker-js/faker');
  const faker = fakerModule?.faker ?? fakerModule?.default ?? fakerModule;
  const user = {
    firstName: faker.person.firstName(),
    lastName: faker.person.lastName(),
    email: faker.internet.email(),
    address: faker.location.streetAddress(),
    state: faker.location.state(),
    city: faker.location.city(),
    zipcode: faker.location.zipCode(),
    mobileNumber: faker.phone.number().replace(/\D/g, ''),
  };
  const displayName = `${user.firstName} ${user.lastName}`;

  await signupPage.open();
  await signupPage.goToSignup();
  await signupPage.submitSignupForm(displayName, user.email);

  await signupPage.fillAccountDetails({
    password: process.env.SIGNUP_PASSWORD || 'Password123!',
    firstName: user.firstName,
    lastName: user.lastName,
    address: user.address,
    state: user.state,
    city: user.city,
    zipcode: user.zipcode,
    mobileNumber: user.mobileNumber,
  });

  await signupPage.submitAccountCreation();
  await signupPage.expectAccountCreated();
});