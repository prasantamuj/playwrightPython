import re
from playwright.sync_api import Page, expect

def test_has_title(page: Page):
    page.goto("https://google.com")
    expect(page).to_have_title(re.compile("Google"))
    print("Test Pass")
    page.locator('[name="q"]').fill("playwright")