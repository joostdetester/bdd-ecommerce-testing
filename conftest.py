"""
Pytest fixtures and configuration for BDD tests
"""
import pytest
import allure
import asyncio
from playwright.sync_api import sync_playwright
from pages.home_page import HomePage
from pages.cart_page import CartPage


@pytest.fixture(scope="session")
def event_loop():
    """Create an event loop for the session"""
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session")
def browser():
    """Create browser instance for the test session"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()


@pytest.fixture
def context(browser):
    """Create browser context for each test"""
    context = browser.new_context()
    yield context
    context.close()


@pytest.fixture
def page(context):
    """Create a new page for each test"""
    page = context.new_page()
    yield page
    page.close()


@pytest.fixture
def home_page(page):
    """Create HomePage instance"""
    return HomePage(page)


@pytest.fixture
def cart_page(page):
    """Create CartPage instance"""
    return CartPage(page)



