from faker import Faker

fake = Faker()

def generate_user():
    """Generates a random user with realistic data."""
    return {
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "email": fake.email(),
        "password": fake.password(length=12),
        "address": fake.address(),
        "phone_number": fake.phone_number(),
        "state": fake.state(),
        "city": fake.city(),
        "zipcode": fake.zipcode()
    }