"""
Login Test Cases for Moodle Demo - CORRECTED VERSION
URL: https://school.moodledemo.net
Password: moodle25 (NOT moodle)
"""

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time


class TestMoodleLogin:
    """Test suite for Moodle login functionality"""

    @pytest.fixture
    def driver(self):
        """Setup Chrome driver for each test"""
        print("\n🚀 Starting Chrome browser...")
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        driver.maximize_window()
        driver.implicitly_wait(10)
        yield driver
        print("\n🔚 Closing browser...")
        driver.quit()

    # =========================================================
    # TEST 1: Valid Student Login
    # =========================================================
    def test_valid_student_login(self, driver):
        """TC-LOGIN-001: Valid student login with correct credentials"""
        print("\n" + "=" * 60)
        print("TEST: Valid Student Login")
        print("=" * 60)

        driver.get("https://school.moodledemo.net")
        print("✓ Opened Moodle login page")

        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.ID, "username")))

        # Enter credentials - CORRECTED PASSWORD
        driver.find_element(By.ID, "username").send_keys("student")
        driver.find_element(By.ID, "password").send_keys("moodle25")
        print("✓ Entered username: student")
        print("✓ Entered password: moodle25")

        driver.find_element(By.ID, "loginbtn").click()
        print("✓ Clicked login button")

        time.sleep(3)

        current_url = driver.current_url
        print(f"✓ Current URL: {current_url}")

        if "my" in current_url or "dashboard" in current_url:
            print("✅ Student login successful!")
            driver.save_screenshot("screenshots/student_login_success.png")
            assert True
        else:
            print("❌ Student login failed")
            driver.save_screenshot("screenshots/student_login_failed.png")
            assert False, "Student login failed"

    # =========================================================
    # TEST 2: Valid Teacher Login
    # =========================================================
    def test_valid_teacher_login(self, driver):
        """TC-LOGIN-002: Valid teacher login with correct credentials"""
        print("\n" + "=" * 60)
        print("TEST: Valid Teacher Login")
        print("=" * 60)

        driver.get("https://school.moodledemo.net")
        print("✓ Opened Moodle login page")

        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.ID, "username")))

        driver.find_element(By.ID, "username").send_keys("teacher")
        driver.find_element(By.ID, "password").send_keys("moodle25")
        print("✓ Entered username: teacher")
        print("✓ Entered password: moodle25")

        driver.find_element(By.ID, "loginbtn").click()
        print("✓ Clicked login button")

        time.sleep(3)

        current_url = driver.current_url
        print(f"✓ Current URL: {current_url}")

        if "my" in current_url or "dashboard" in current_url:
            print("✅ Teacher login successful!")
            driver.save_screenshot("screenshots/teacher_login_success.png")
            assert True
        else:
            print("❌ Teacher login failed")
            driver.save_screenshot("screenshots/teacher_login_failed.png")
            assert False, "Teacher login failed"

    # =========================================================
    # TEST 3: Valid Admin (Dean) Login
    # =========================================================
    def test_valid_admin_login(self, driver):
        """TC-LOGIN-003: Valid admin/manager login with correct credentials"""
        print("\n" + "=" * 60)
        print("TEST: Valid Admin (Dean) Login")
        print("=" * 60)

        driver.get("https://school.moodledemo.net")
        print("✓ Opened Moodle login page")

        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.ID, "username")))

        driver.find_element(By.ID, "username").send_keys("manager")
        driver.find_element(By.ID, "password").send_keys("moodle25")
        print("✓ Entered username: manager (Dean/Admin)")
        print("✓ Entered password: moodle25")

        driver.find_element(By.ID, "loginbtn").click()
        print("✓ Clicked login button")

        time.sleep(3)

        current_url = driver.current_url
        print(f"✓ Current URL: {current_url}")

        if "my" in current_url or "dashboard" in current_url or "admin" in current_url:
            print("✅ Admin login successful!")
            driver.save_screenshot("screenshots/admin_login_success.png")
            assert True
        else:
            print("❌ Admin login failed")
            driver.save_screenshot("screenshots/admin_login_failed.png")
            assert False, "Admin login failed"

    # =========================================================
    # TEST 4: Invalid Login - Wrong Password
    # =========================================================
    def test_invalid_login_wrong_password(self, driver):
        """TC-LOGIN-004: Invalid login with wrong password"""
        print("\n" + "=" * 60)
        print("TEST: Invalid Login - Wrong Password")
        print("=" * 60)

        driver.get("https://school.moodledemo.net")
        print("✓ Opened Moodle login page")

        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.ID, "username")))

        # Correct username but wrong password (old 'moodle')
        driver.find_element(By.ID, "username").send_keys("student")
        driver.find_element(By.ID, "password").send_keys("moodle")
        print("✓ Entered username: student")
        print("✓ Entered password: moodle (INCORRECT - should be moodle25)")

        driver.find_element(By.ID, "loginbtn").click()
        print("✓ Clicked login button")

        time.sleep(2)

        # Check for error message
        try:
            error = driver.find_element(By.CLASS_NAME, "alert-danger")
            print(f"✓ Error message displayed: {error.text}")
            driver.save_screenshot("screenshots/invalid_login_error.png")
            assert True
        except:
            print("❌ No error message found")
            driver.save_screenshot("screenshots/invalid_login_no_error.png")
            assert False, "No error message for invalid login"

    # =========================================================
    # TEST 5: Login Page Elements
    # =========================================================
    def test_login_page_elements(self, driver):
        """Verify all login page elements are present"""
        print("\n" + "=" * 60)
        print("TEST: Login Page Elements Verification")
        print("=" * 60)

        driver.get("https://school.moodledemo.net")
        print("✓ Opened Moodle login page")

        wait = WebDriverWait(driver, 10)

        username = wait.until(EC.presence_of_element_located((By.ID, "username")))
        assert username.is_displayed()
        print("✓ Username field present")

        password = driver.find_element(By.ID, "password")
        assert password.is_displayed()
        print("✓ Password field present")

        login_btn = driver.find_element(By.ID, "loginbtn")
        assert login_btn.is_displayed()
        print("✓ Login button present")

        print("✅ All login page elements verified!")
        driver.save_screenshot("screenshots/login_page_elements.png")


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("📚 MOODLE DEMO LOGIN TESTING SUITE")
    print("=" * 60)
    print("🌐 Demo URL: https://school.moodledemo.net")
    print("👥 Roles: student, teacher, manager, parent")
    print("🔑 Password: moodle25 (ALL roles)")
    print("=" * 60)

    pytest.main([__file__, "-v"])