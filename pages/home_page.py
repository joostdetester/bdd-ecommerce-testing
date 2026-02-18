"""
Page Object Model for the Home Page
"""
from playwright.sync_api import Page


class HomePage:
    """Page Object for the E-commerce home page"""

    def __init__(self, page: Page):
        self.page = page
        self.base_url = "https://rahulshettyacademy.com/seleniumPractise/#/"

        # Selectors
        self.search_input = "input[type='search']"
        self.add_to_cart_button = "button:has-text('Add To Cart')"
        self.cart_icon = "a.cart-icon"
        self.cart_count = "span.badge"

    def navigate(self):
        """Navigate to the home page"""
        self.page.goto(self.base_url, timeout=60000)
        self.page.wait_for_load_state("load", timeout=60000)

    def search_product(self, product_name: str):
        """
        Search for a product by name

        Args:
            product_name: Name of the product to search for
        """
        search_box = self.page.query_selector(self.search_input)
        if search_box:
            search_box.fill(product_name)
            self.page.keyboard.press("Enter")
            self.page.wait_for_timeout(2000)
        else:
            raise Exception("Search box not found")

    def get_add_to_cart_buttons(self) -> list:
        """
        Get all Add to Cart buttons on the page

        Returns:
            List of Add to Cart button elements
        """
        buttons = self.page.query_selector_all(self.add_to_cart_button)
        return buttons

    def add_first_product_to_cart(self):
        """Add the first product from search results to cart"""
        buttons = self.get_add_to_cart_buttons()
        if buttons:
            # Scroll to button if needed
            buttons[0].scroll_into_view_if_needed()
            buttons[0].click()
            # Wait for cart to update
            self.page.wait_for_timeout(2000)
        else:
            raise Exception("No Add to Cart buttons found")

    def get_cart_count(self) -> int:
        """
        Get the current cart item count

        Returns:
            Number of items in cart
        """
        try:
            # Try multiple selectors for the cart count
            selectors = [
                "span.badge",
                "[class*='badge']",
                "[class*='cart-count']",
                "span:has-text('0')",
            ]

            for selector in selectors:
                try:
                    cart_element = self.page.query_selector(selector)
                    if cart_element:
                        count_text = cart_element.inner_text()
                        if count_text and count_text.isdigit():
                            return int(count_text)
                except:
                    continue

            return 0
        except Exception as e:
            print(f"Error getting cart count: {e}")
            return 0

    def click_cart_icon(self):
        """Click on the cart icon to navigate to cart page"""
        cart_selectors = [
            "a.cart-icon",
            "button.cart-icon",
            "a[class*='cart']",
            "button[class*='cart']",
            "[aria-label='Cart']",
        ]

        for selector in cart_selectors:
            try:
                cart_button = self.page.query_selector(selector)
                if cart_button:
                    # Scroll into view
                    cart_button.scroll_into_view_if_needed()
                    self.page.wait_for_timeout(500)
                    # Try to click
                    try:
                        cart_button.click(timeout=5000)
                        self.page.wait_for_timeout(2000)
                        # Check if navigation happened
                        current_url = self.page.url
                        if "cart" in current_url.lower():
                            return True
                    except:
                        continue
            except:
                continue

        # If direct click didn't work, try using keyboard
        try:
            self.page.keyboard.press("Tab")
            self.page.keyboard.press("Enter")
            self.page.wait_for_timeout(2000)
            return True
        except:
            pass

        raise Exception("Cart icon not found or not clickable")

    def is_product_in_page(self, product_name: str) -> bool:
        """
        Check if a product is visible on the page

        Args:
            product_name: Name of the product to check

        Returns:
            True if product is found, False otherwise
        """
        page_content = self.page.content()
        return product_name.lower() in page_content.lower()

    def get_current_url(self) -> str:
        """Get the current page URL"""
        return self.page.url





