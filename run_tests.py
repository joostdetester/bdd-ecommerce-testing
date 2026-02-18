"""
Run BDD tests with Allure reporting
"""
import subprocess
import sys
import webbrowser
from pathlib import Path


def run_tests():
    """Run BDD tests and generate Allure report"""

    print("╔════════════════════════════════════════════════════════╗")
    print("║         BDD Test Execution with Allure Reporting      ║")
    print("╚════════════════════════════════════════════════════════╝\n")

    # Run tests with Allure reporting
    print("▶ Running BDD tests...")
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/test_ecommerce.py",
         "-v", "--alluredir=allure-results"],
        capture_output=False
    )

    if result.returncode != 0:
        print("\n❌ Tests failed")
        return False

    print("\n✅ Tests completed successfully")

    # Generate and open Allure report
    print("\n▶ Generating Allure report...")
    subprocess.run(["allure", "generate", "allure-results", "-o", "allure-report", "-c"])

    print("✅ Allure report generated")

    # Open report in browser
    report_path = Path("allure-report/index.html").absolute()
    print(f"\n▶ Opening Allure report in browser: {report_path}")
    webbrowser.open(f"file://{report_path}")

    return True


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)

