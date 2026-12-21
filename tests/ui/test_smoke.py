import re
from playwright.sync_api import Page, expect

def test_smoke(page: Page):
    page.goto("http://localhost:3456/")
    expect(page.locator("#image-title")).to_have_text(re.compile("Witaj ponownie!"))


