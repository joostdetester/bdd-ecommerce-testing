# BDD E-Commerce Testing Project with Playwright and Allure Reporting

A Behavior-Driven Development (BDD) testing project for e-commerce applications using:
- **Playwright** for browser automation
- **pytest-bdd** for BDD scenario execution
- **Page Object Model** for maintainable test code
- **Allure** for comprehensive test reporting

## Project Structure

```
bdd_project/
├── features/
│   └── ecommerce.feature          # BDD scenarios in Gherkin format
├── pages/
│   ├── __init__.py                # Page objects package
│   ├── home_page.py               # Home page page object
│   └── cart_page.py               # Cart page page object
├── tests/
│   ├── __init__.py                # Tests package
│   └── test_ecommerce.py          # Step implementations
├── conftest.py                    # Pytest fixtures and configuration
├── pytest.ini                     # Pytest configuration
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## Installation

1. Navigate to the project directory:
```bash
cd bdd_project
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install Playwright browsers:
```bash
playwright install chromium
```

## Running Tests

### Run all tests with Allure reporting:
```bash
pytest --alluredir=allure-results
```

### Run specific tests:
```bash
pytest tests/test_ecommerce.py -v
```

### Run tests in headless mode:
```bash
# Edit conftest.py and change headless=False to headless=True
pytest --alluredir=allure-results
```

### Generate Allure report:
```bash
allure serve allure-results
```

This will open a browser with the detailed test report including:
- Test results
- Timeline
- Screenshots
- Error logs
- Test duration

## BDD Scenarios

The project includes the following test scenarios in `features/ecommerce.feature`:

1. **User can search for products** - Validates product search functionality
2. **User can add a product to cart** - Tests adding products to shopping cart
3. **User can view cart contents** - Verifies cart page navigation and display
4. **User can verify product details in cart** - Validates product information in cart

## Page Object Model

### HomePage
Located in `pages/home_page.py`

**Key Methods:**
- `navigate()` - Navigate to the home page
- `search_product(product_name)` - Search for a product
- `add_first_product_to_cart()` - Add first search result to cart
- `get_cart_count()` - Get number of items in cart
- `click_cart_icon()` - Navigate to cart page
- `is_product_in_page(product_name)` - Check if product is visible

### CartPage
Located in `pages/cart_page.py`

**Key Methods:**
- `is_cart_page_displayed()` - Verify cart page is shown
- `get_cart_items()` - Get all items in cart
- `is_product_in_cart(product_name)` - Check if product is in cart
- `get_product_quantity(product_name)` - Get product quantity
- `get_product_name_from_cart()` - Get product name from cart

## Step Definitions

All step definitions are implemented in `tests/test_ecommerce.py` using the `@given`, `@when`, and `@then` decorators from `pytest-bdd`.

**Features:**
- Automatic screenshot capture at key steps
- Allure step reporting with detailed logs
- Comprehensive assertions

## Example Test Output

```
SCENARIO: User can search for products
  ✓ Given the user navigates to the e-commerce home page
  ✓ When the user searches for "banana"
  ✓ Then the search results should display products containing "banana"

SCENARIO: User can add a product to cart
  ✓ Given the user navigates to the e-commerce home page
  ✓ When the user searches for "banana"
  ✓ And the user adds the first product to cart
  ✓ Then the cart count should be incremented
  ✓ And the cart should contain at least one product
```

## Configuration

### Pytest Configuration (pytest.ini)
- asyncio_mode: auto (for async test support)
- testpaths: tests directory
- Allure report directory: allure-results

### Fixtures (conftest.py)
- `browser` - Session-scoped browser instance
- `context` - Test-scoped browser context
- `page` - Test-scoped page instance
- `home_page` - HomePage object instance
- `cart_page` - CartPage object instance
- `setup_home_page` - Pre-navigated HomePage

## Best Practices Used

1. **Page Object Model** - Separates page interactions from test logic
2. **DRY Principle** - Reusable fixtures and page methods
3. **Clear Naming** - Descriptive method and variable names
4. **Error Handling** - Try-catch blocks for resilient selectors
5. **Visual Reporting** - Screenshots captured in Allure
6. **Async/Await** - Modern async test execution with Playwright

## Extending the Project

To add new test scenarios:

1. Add scenario to `features/ecommerce.feature`
2. Create corresponding step definitions in `tests/test_ecommerce.py`
3. Add page object methods as needed to `pages/home_page.py` or `pages/cart_page.py`

To add new page objects:

1. Create new file in `pages/` directory
2. Extend with selectors and methods
3. Create fixture in `conftest.py`
4. Use in step definitions

## Troubleshooting

### Timeout issues
- Increase timeout values in page objects (e.g., `timeout=60000`)
- Check internet connectivity
- Verify website is accessible

### Selector issues
- Use `page.screenshot()` to see current state
- Update selectors in page objects
- Use multiple selector fallbacks

### Async issues
- Ensure `pytest-asyncio` is installed
- Use `await` with all async methods
- Check `asyncio_mode = auto` in pytest.ini

## Contact & Support

For issues or questions, refer to:
- [Playwright Documentation](https://playwright.dev/python/)
- [pytest-bdd Documentation](https://pytest-bdd.readthedocs.io/)
- [Allure Documentation](https://docs.qameta.io/allure/)

