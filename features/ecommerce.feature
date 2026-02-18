Feature: E-commerce Product Management
  As a customer
  I want to browse and purchase products
  So that I can get what I need

  Background:
    Given the user navigates to the e-commerce home page

  Scenario: User can search for products
    When the user searches for banana
    Then the search results should display products containing banana

  Scenario: User can add a product to cart
    When the user searches for banana
    And the user adds the first product to cart
    Then the cart count should be incremented
    And the cart should contain at least one product

  Scenario: User can verify product in cart exists
    When the user searches for banana
    And the user adds the first product to cart
    Then the banana product should be verified in cart
    And the product visibility should be confirmed



