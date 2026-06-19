---
name: testing-login
description: Test the Playwright/pytest login suite against saucedemo.com. Use when verifying login page object or test changes in this repo.
---

# Testing the saucedemo login suite

This repo is a Playwright + pytest Page Object Model framework targeting https://www.saucedemo.com/ (its landing page IS the login page).

## Setup
```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
playwright install chromium   # one-time; or `playwright install --with-deps chromium` in CI
```

## Run
```bash
pytest                 # headless, all tests
pytest --headed        # visible browser (separate Chromium window on the desktop)
pytest --headed --slowmo 1200   # slow actions down so they are recordable
python run_tests.py    # generates a self-contained HTML report under reports/
```
Base URL comes from `--base-url` in `pytest.ini`. Override for other envs: `pytest --base-url <url>`.

## Test accounts (saucedemo, all password `secret_sauce`)
Defined in `utils/users.py`:
- `valid_user` → `standard_user` (logs in, lands on `/inventory.html`, header "Products")
- `locked_out_user` → error "Epic sadface: Sorry, this user has been locked out."
- `invalid_user` → bogus creds → error "Epic sadface: Username and password do not match any user in this service."
These accounts are public demo creds, not secrets.

## Key assertions that distinguish working vs broken
- Valid login: URL matches `inventory.html` AND `.title` text == `Products`.
- Invalid vs locked-out produce DIFFERENT error text read live from `[data-test="error"]` — a broken locator/flow fails these rather than silently passing.

## Tip: capturing UI for recordings
The headless/headed suite closes the browser at teardown, so the post-login Inventory page flashes by too fast to screenshot. To visually demonstrate a state, drive the real page objects in a short throwaway script with `headless=False` and a `page.wait_for_timeout(...)` pause on the target page (e.g. import `LoginPage`, call `login_with_valid_user`, then pause). Delete the script after; do not commit it.

## Devin Secrets Needed
None. saucedemo is public and uses fixed demo credentials.
