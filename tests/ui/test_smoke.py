
import re
import pytest
from playwright.sync_api import Page, expect

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "locale": "en-US"
    }

def test_smoke(page: Page):
    page.goto("http://localhost:3456/")
    expect(page.locator(".image-title")).to_have_text(("Welcome Back!"))

