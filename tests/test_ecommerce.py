"""
BDD Step implementations for E-commerce tests
"""
import pytest
import allure
from pytest_bdd import given, when, then, scenarios
from pages.home_page import HomePage
from pages.cart_page import CartPage

# Load all scenarios from ecommerce.feature
scenarios('../features/ecommerce.feature')


@given("the user navigates to the e-commerce home page")
def user_navigates_to_home_page(home_page: HomePage):
    """Given step: Navigate to home page"""
    with allure.step("Navigate to e-commerce home page"):
        home_page.navigate()
        assert home_page.get_current_url() is not None


@when("the user searches for banana")
def user_searches_for_product(home_page: HomePage):
    """When step: Search for a product"""
    with allure.step("Search for product: banana"):
        home_page.search_product("banana")
        allure.attach(
            home_page.page.screenshot(type="png"),
            name="search_results_banana",
            attachment_type=allure.attachment_type.PNG
        )


@then("the search results should display products containing banana")
def search_results_should_display_product(home_page: HomePage):
    """Then step: Verify search results contain the product"""
    with allure.step("Verify search results contain banana"):
        is_product_found = home_page.is_product_in_page("banana")
        assert is_product_found, "Product 'banana' not found in search results"


@when("the user adds the first product to cart")
def user_adds_first_product_to_cart(home_page: HomePage):
    """When step: Add first product to cart"""
    with allure.step("Add first product to cart"):
        home_page.add_first_product_to_cart()
        allure.attach(
            home_page.page.screenshot(type="png"),
            name="product_added_to_cart",
            attachment_type=allure.attachment_type.PNG
        )


@then("the cart count should be incremented")
def cart_count_should_be_incremented(home_page: HomePage):
    """Then step: Verify cart count is incremented"""
    with allure.step("Verify cart count is incremented"):
        cart_count = home_page.get_cart_count()
        assert cart_count >= 1, "Cart count was not incremented"


@then("the cart should contain at least one product")
def cart_should_contain_product(home_page: HomePage):
    """Then step: Verify cart contains product"""
    with allure.step("Verify cart contains at least one product"):
        cart_count = home_page.get_cart_count()
        assert cart_count >= 1, "Cart is empty"


@when("the user clicks on the cart icon")
def user_clicks_cart_icon(home_page: HomePage):
    """When step: Click on cart icon"""
    with allure.step("Click on cart icon"):
        home_page.click_cart_icon()
        allure.attach(
            home_page.page.screenshot(type="png"),
            name="cart_icon_clicked",
            attachment_type=allure.attachment_type.PNG
        )


@then("the banana product should be verified in cart")
def banana_product_should_be_verified(home_page: HomePage):
    """Then step: Verify banana product is in page content"""
    with allure.step("Verify banana product is in page content"):
        is_visible = home_page.is_product_in_page("banana")
        assert is_visible, "Banana product not found in page content"


@then("the product visibility should be confirmed")
def product_visibility_should_be_confirmed(home_page: HomePage):
    """Then step: Confirm product visibility with screenshot"""
    with allure.step("Confirm product visibility"):
        allure.attach(
            home_page.page.screenshot(type="png"),
            name="product_visibility_confirmed",
            attachment_type=allure.attachment_type.PNG
        )




