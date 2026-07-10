export interface User {
  firstName: string;
  lastName: string;
  email: string;
  address: string;
  state: string;
  city: string;
  zipcode: string;
  mobileNumber: string;
}
// Lightweight fallback generator in case faker cannot be loaded at runtime.
export const generateUser = (): User => {
  const r = Math.floor(Math.random() * 10000);
  const firstName = `User${r}`;
  const lastName = `Test${r}`;
  return {
    firstName,
    lastName,
    email: `${firstName.toLowerCase()}.${lastName.toLowerCase()}@example.com`,
    address: `${r} Test Street`,
    state: 'Test State',
    city: 'Test City',
    zipcode: String(10000 + (r % 90000)),
    mobileNumber: String(6000000000 + (r % 1000000000)),
  };
};

export default generateUser;
