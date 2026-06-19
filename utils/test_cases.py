# Test case descriptions kept alongside the suite for traceability.
# For maintainability, cases could be split per page; here they are listed together.


def case_description(number):
    return testCases[number]


testCases = [
    # [severity, description]
    ['Blocker', 'When user opens saucedemo, the login page should be displayed'],
    ['Blocker', 'When user logs in with a valid user, they should see the Inventory page'],
    ['Blocker', 'When user logs in with an invalid user, they should see an error message'],
    ['Blocker', 'When a locked-out user logs in, they should see a locked-out error message'],
]
