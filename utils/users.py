# Test data for saucedemo.com. All accounts share the same password.
# See https://www.saucedemo.com/ for the list of accepted users.
PASSWORD = "secret_sauce"

users = [
    {"name": "valid_user", "username": "standard_user", "password": PASSWORD},
    {"name": "locked_out_user", "username": "locked_out_user", "password": PASSWORD},
    {"name": "invalid_user", "username": "no_such_user", "password": "wrong_password"},
]


def get_user(name):
    try:
        return next(user for user in users if user["name"] == name)
    except StopIteration:
        print("\n     User %s is not defined, enter a valid user.\n" % name)
        return None
