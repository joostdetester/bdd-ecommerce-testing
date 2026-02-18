# BDD E-Commerce Testing Project - Setup & Execution Guide

## 📋 Project Overview

This is a fully functional **Behavior-Driven Development (BDD)** testing project with:
- ✅ **Page Object Model** (POM) design pattern
- ✅ **Playwright** for browser automation
- ✅ **pytest-bdd** for Gherkin scenario execution
- ✅ **Allure** for comprehensive test reporting with screenshots
- ✅ **Sync Playwright API** for straightforward automation

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)

**Windows:**
```bash
run_tests.bat
```

**Linux/Mac:**
```bash
bash run_tests.sh
chmod +x run_tests.sh
./run_tests.sh
```

### Option 2: Manual Setup

1. **Install Dependencies:**
```bash
pip install -r requirements.txt
playwright install chromium
```

2. **Run Tests:**
```bash
pytest tests/test_ecommerce.py -v --alluredir=allure-results
```

3. **View Allure Report:**
```bash
allure serve allure-results
```

## 📁 Project Structure

```
bdd_project/
├── features/
│   └── ecommerce.feature              # BDD scenarios in Gherkin format
├── pages/
│   ├── __init__.py                    # Package initialization
│   ├── home_page.py                   # Home page page object
│   └── cart_page.py                   # Cart page page object (expandable)
├── tests/
│   ├── __init__.py                    # Package initialization
│   └── test_ecommerce.py              # BDD step implementations
├── conftest.py                        # Pytest fixtures & configuration
├── pytest.ini                         # Pytest configuration
├── requirements.txt                   # Python dependencies
├── run_tests.bat                      # Windows automation script
├── run_tests.sh                       # Unix automation script
├── README.md                          # Main documentation
└── SETUP.md                           # This file
```

## 🏗️ Architecture

### Page Object Model (POM)

The project uses the Page Object Model pattern to abstract page interactions from test logic:

**HomePage (pages/home_page.py):**
- `navigate()` - Navigate to home page
- `search_product(product_name)` - Search for products
- `add_first_product_to_cart()` - Add first product to cart
- `get_cart_count()` - Get number of items in cart
- `is_product_in_page(product_name)` - Check product visibility

**CartPage (pages/cart_page.py):**
- `is_cart_page_displayed()` - Verify cart page loaded
- `get_cart_items()` - Get all cart items
- `is_product_in_cart(product_name)` - Check product in cart
- `get_product_quantity(product_name)` - Get product quantity

### BDD Implementation

**Feature File (features/ecommerce.feature):**
Written in Gherkin syntax with clear scenarios:
```gherkin
Feature: E-commerce Product Management
  Scenario: User can search for products
    When the user searches for banana
    Then the search results should display products containing banana
```

**Step Definitions (tests/test_ecommerce.py):**
Python functions mapped to Gherkin steps:
```python
@when("the user searches for banana")
def user_searches_for_product(home_page: HomePage):
    home_page.search_product("banana")
```

### Fixtures & Configuration

**conftest.py:**
- Session-scoped browser instance
- Test-scoped context and page instances
- Page object fixtures for easy injection

## 🧪 Test Execution

### Run All Tests
```bash
pytest tests/test_ecommerce.py -v
```

### Run Specific Scenario
```bash
pytest tests/test_ecommerce.py::test_user_can_search_for_products -v
```

### Run with Allure Reporting
```bash
pytest tests/test_ecommerce.py -v --alluredir=allure-results
```

### Run in Headless Mode
Edit `conftest.py` and change:
```python
browser = await p.chromium.launch(headless=True)  # Default: False (headed mode)
```

## 📊 Allure Reporting

### Generate Report
```bash
allure generate allure-results -o allure-report -c
```

### Serve Report (Open in Browser)
```bash
allure serve allure-results
```

### Report Features
- ✅ Test execution timeline
- ✅ Screenshots at key steps
- ✅ Step-by-step breakdown
- ✅ Error logs and stack traces
- ✅ Test duration analytics
- ✅ Pass/fail statistics

## 🧬 Current Test Scenarios

### 1. User can search for products
**Status:** ✅ PASSING

Steps:
1. Navigate to e-commerce home page
2. Search for "banana"
3. Verify search results contain banana

### 2. User can add a product to cart
**Status:** ✅ PASSING

Steps:
1. Navigate to home page
2. Search for "banana"
3. Add first product to cart
4. Verify cart count is incremented
5. Verify cart contains at least one product

### 3. User can verify product in cart exists
**Status:** ✅ PASSING

Steps:
1. Navigate to home page
2. Search for "banana"
3. Add first product to cart
4. Verify banana product is in page content
5. Confirm product visibility with screenshot

## 🔧 Extending the Project

### Add New Test Scenario

1. **Add scenario to feature file:**
```gherkin
Scenario: User can apply discount code
  When the user enters discount code "SAVE20"
  Then the cart total should be reduced
```

2. **Create page object methods in pages/home_page.py:**
```python
def apply_discount_code(self, code: str):
    """Apply a discount code"""
    discount_input = self.page.query_selector("input[name='discount']")
    discount_input.fill(code)
    self.page.query_selector("button[type='submit']").click()
```

3. **Implement step definitions in tests/test_ecommerce.py:**
```python
@when('the user enters discount code "SAVE20"')
def user_applies_discount(home_page: HomePage):
    with allure.step("Apply discount code SAVE20"):
        home_page.apply_discount_code("SAVE20")
```

### Add New Page Object

1. **Create pages/checkout_page.py:**
```python
from playwright.sync_api import Page

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
    
    def fill_shipping_address(self, address: str):
        # Implementation
        pass
```

2. **Add fixture in conftest.py:**
```python
@pytest.fixture
def checkout_page(page):
    return CheckoutPage(page)
```

3. **Use in test steps:**
```python
@when("the user fills shipping address")
def user_fills_address(checkout_page: CheckoutPage):
    checkout_page.fill_shipping_address("123 Main St")
```

## 🐛 Troubleshooting

### Tests Timeout

**Problem:** Tests timing out during page load

**Solutions:**
- Increase timeout in page objects:
  ```python
  self.page.goto(url, timeout=60000)  # 60 seconds
  ```
- Check internet connectivity
- Verify website is accessible

### Selector Not Found

**Problem:** "No Add to Cart buttons found"

**Solutions:**
- Update selector in page object to match actual website
- Use `page.screenshot()` to see current state
- Try fallback selectors (already implemented)
- Inspect website HTML to find correct selector

### Browser Not Launching

**Problem:** "Browser could not be launched"

**Solutions:**
- Ensure Chromium is installed:
  ```bash
  playwright install chromium
  ```
- Check browser permissions
- Clear cache: `rm -rf .pytest_cache`

### Allure Report Not Generating

**Problem:** "allure command not found"

**Solutions:**
- Install Allure:
  ```bash
  npm install -g allure-commandline
  # OR
  pip install allure-behave
  ```
- On Windows, use scoop:
  ```bash
  scoop install allure
  ```

## 📚 Key Technologies

| Technology | Version | Purpose |
|-----------|---------|---------|
| Playwright | 1.40.0+ | Browser automation |
| pytest | 7.4.3+ | Test framework |
| pytest-bdd | 6.1.1+ | BDD scenario execution |
| Allure | 2.13.2+ | Test reporting |
| Python | 3.8+ | Programming language |

## 💡 Best Practices Implemented

✅ **Page Object Model** - Separates UI interactions from test logic
✅ **DRY Principle** - Reusable fixtures and page methods
✅ **Clear Naming** - Descriptive method and variable names
✅ **Error Handling** - Try-catch blocks for resilient automation
✅ **Visual Reporting** - Screenshots at key steps
✅ **Gherkin Syntax** - Readable business-focused scenarios
✅ **Explicit Waits** - Proper synchronization mechanisms
✅ **Configuration Management** - Centralized pytest.ini

## 🔗 Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [pytest-bdd Documentation](https://pytest-bdd.readthedocs.io/)
- [Allure Documentation](https://docs.qameta.io/allure/)
- [Gherkin Syntax Guide](https://cucumber.io/docs/gherkin/reference/)
- [Page Object Model Pattern](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)

## 📝 Example Commands

### Run tests and view report
```bash
pytest tests/test_ecommerce.py -v --alluredir=allure-results && allure serve allure-results
```

### Run specific test with full trace
```bash
pytest tests/test_ecommerce.py::test_user_can_search_for_products -vv --tb=long
```

### Run tests in headless mode
```bash
# Edit conftest.py first, then:
pytest tests/test_ecommerce.py -v
```

### Generate HTML report
```bash
allure generate allure-results -o allure-report && start allure-report/index.html
```

## 🎯 Success Criteria

✅ All 3 test scenarios passing
✅ Screenshots captured at key steps
✅ Allure report generates successfully
✅ POM design pattern implemented
✅ Clear and maintainable code
✅ Comprehensive documentation

## 📞 Support

For issues or questions:
1. Check TROUBLESHOOTING section above
2. Review test output and screenshots
3. Inspect browser with `page.screenshot()`
4. Check pytest verbose output: `-vv`
5. Enable full traceback: `--tb=long`

---

**Last Updated:** February 18, 2025
**Project Status:** ✅ Fully Functional
**Tests Passing:** 3/3 (100%)

