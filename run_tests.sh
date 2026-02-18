#!/bin/bash
# Quick start script to run BDD tests with Allure reporting

echo "╔════════════════════════════════════════════════════════╗"
echo "║         BDD E-Commerce Test Suite - Quick Start       ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""

# Check if dependencies are installed
echo "📦 Checking dependencies..."
pip list | grep -q pytest || pip install pytest
pip list | grep -q pytest-bdd || pip install pytest-bdd
pip list | grep -q playwright || pip install playwright
pip list | grep -q allure-pytest || pip install allure-pytest

echo "✅ Dependencies installed"
echo ""

# Install browser drivers
echo "🌐 Installing Playwright browsers..."
playwright install chromium

echo ""
echo "▶ Running BDD tests..."
echo ""

# Run tests with Allure reporting
python -m pytest tests/test_ecommerce.py -v --alluredir=allure-results

echo ""
echo "✅ Tests completed!"
echo ""

# Generate Allure report
echo "📊 Generating Allure report..."
allure generate allure-results -o allure-report -c

echo ""
echo "🌐 Opening Allure report in browser..."
allure serve allure-results

echo ""
echo "Report generation complete!"

