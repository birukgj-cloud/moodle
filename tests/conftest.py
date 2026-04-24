"""
Pytest Configuration - Fixtures, Hooks, and Setup
Supports Chrome, Firefox, and Edge browsers
"""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.chrome.service import Service
import os
import time


def pytest_addoption(parser):
    """Add command line options for browser selection"""
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to run tests: chrome, firefox, edge"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode"
    )


@pytest.fixture
def driver(request):
    """Setup WebDriver for each test - Supports Chrome, Firefox, Edge"""

    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    print(f"\n🚀 Starting {browser} browser (headless: {headless})")

    # Chrome Browser
    if browser.lower() == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless")
        options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

    # Firefox Browser
    elif browser.lower() == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        service = Service(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)

    # Edge Browser
    elif browser.lower() == "edge":
        options = EdgeOptions()
        if headless:
            options.add_argument("--headless")
        service = Service(EdgeChromiumDriverManager().install())
        driver = webdriver.Edge(service=service, options=options)

    # Default to Chrome if browser not recognized
    else:
        print(f"⚠️ Browser '{browser}' not recognized. Defaulting to Chrome.")
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless")
        options.add_argument("--start-maximized")
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

    driver.implicitly_wait(10)
    driver.set_page_load_timeout(30)

    yield driver

    print("\n🔚 Closing browser...")
    driver.quit()


@pytest.fixture
def base_url():
    """Get base URL"""
    return "https://school.moodledemo.net"


@pytest.fixture
def credentials():
    """Get test credentials"""
    return {
        "student": {"username": "student", "password": "moodle25"},
        "teacher": {"username": "teacher", "password": "moodle25"},
        "admin": {"username": "manager", "password": "moodle25"},
        "parent": {"username": "parent", "password": "moodle25"}
    }


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):  # noqa: ARG001
    """
    Take screenshot on test failure.
    The 'call' parameter is required by pytest hook signature but not used.
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        if "driver" in item.fixturenames:
            driver = item.funcargs["driver"]
            screenshot_dir = "screenshots"
            if not os.path.exists(screenshot_dir):
                os.makedirs(screenshot_dir)
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"{screenshot_dir}/failure_{item.name}_{timestamp}.png"
            driver.save_screenshot(filename)
            print(f"\n📸 Screenshot saved: {filename}")


def pytest_configure(config):
    """Configure pytest metadata"""
    config._metadata = {
        "Project": "Moodle Demo Testing",
        "Environment": "Production",
        "Browser": config.getoption("--browser"),
        "Headless": str(config.getoption("--headless"))
    }


def pytest_html_report_title(report):
    """Set HTML report title"""
    report.title = "Moodle Demo Test Execution Report"