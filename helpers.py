import random

def generate_random_email(base_name='tugolukova', random_year=(100, 300), domain="yandex.com"):
    random_num = random.randint(random_year[0], random_year[1])
    email = f"{base_name}{random_num}@{domain}"
    return email

def generate_random_valid_password(digits = 6):
    password = ''.join([str(random.randint(0, 9)) for _ in range(digits)])
    return password

def generate_random_passwords_invalid( digits = 1):
    password_invalid = ''.join([str(random.randint(0, 9)) for _ in range(digits)])
    return password_invalid