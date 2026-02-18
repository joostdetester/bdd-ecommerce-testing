"""
Cart Page Object Model
"""
from playwright.sync_api import Page


class CartPage:
    """Page Object for the E-commerce cart page"""

    def __init__(self, page: Page):
        self.page = page

        # Selectors
        self.product_rows = "tr"
        self.product_name = "p"
        self.product_quantity = "input[type='number']"
        self.checkout_button = "button:has-text('Checkout')"
        self.proceed_button = "button:has-text('Proceed')"

    def is_cart_page_displayed(self) -> bool:
        """
        Check if cart page is displayed

        Returns:
            True if cart page is shown, False otherwise
        """
        self.page.wait_for_timeout(1000)
        return "cart" in self.page.url.lower() or "checkout" in self.page.url.lower()

    def get_cart_items(self) -> list:
        """
        Get all items in the cart

        Returns:
            List of product elements in cart
        """
        items = self.page.query_selector_all(self.product_rows)
        return items

    def is_product_in_cart(self, product_name: str) -> bool:
        """
        Check if a product is visible in the cart

        Args:
            product_name: Name of the product to check

        Returns:
            True if product is in cart, False otherwise
        """
        page_content = self.page.content()
        return product_name.lower() in page_content.lower()

    def get_product_quantity(self, product_name: str) -> int:
        """
        Get the quantity of a specific product in cart

        Args:
            product_name: Name of the product

        Returns:
            Quantity of the product
        """
        items = self.get_cart_items()
        for item in items:
            content = item.inner_text()
            if product_name.lower() in content.lower():
                try:
                    quantity_input = item.query_selector(self.product_quantity)
                    if quantity_input:
                        value = quantity_input.get_attribute("value")
                        return int(value)
                except:
                    pass
        return 0

    def get_product_name_from_cart(self) -> str:
        """
        Get the name of the first product in cart

        Returns:
            Product name
        """
        items = self.get_cart_items()
        if items:
            content = items[0].inner_text()
            return content
        return ""


