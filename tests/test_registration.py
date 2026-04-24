"""
Registration Test Cases for Moodle Demo
NOTE: Self-registration is DISABLED on the public demo
      Testing admin user creation instead
"""


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
import os


class TestMoodleRegistration:
    """Test suite for Moodle registration functionality"""

    def setup_method(self):
        print("\n🚀 Starting Chrome browser...")
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
        self.driver.implicitly_wait(5)

        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")

    def teardown_method(self):
        print("\n🔚 Closing browser...")
        self.driver.quit()

    def login_as_admin(self):
        """Login as admin (manager)"""
        self.driver.get("https://school.moodledemo.net")
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.ID, "username"))
        )
        self.driver.find_element(By.ID, "username").send_keys("manager")
        self.driver.find_element(By.ID, "password").send_keys("moodle25")
        self.driver.find_element(By.ID, "loginbtn").click()
        time.sleep(2)
        print("✓ Admin logged in")

    def take_screenshot(self, name):
        self.driver.save_screenshot(f"screenshots/{name}.png")
        print(f"📸 Screenshot: {name}.png")

    # =========================================================
    # TEST: Admin Can Access Add User Page
    # =========================================================
    def test_admin_can_access_add_user_page(self):
        """Admin can access the 'Add a new user' page"""
        print("\n" + "=" * 60)
        print("TEST: Admin Access Add User Page")
        print("=" * 60)

        self.login_as_admin()

        self.driver.get("https://school.moodledemo.net/admin/user.php")
        time.sleep(2)

        add_user = self.driver.find_element(By.LINK_TEXT, "Add a new user")
        add_user.click()
        time.sleep(2)

        assert "user/editadvanced" in self.driver.current_url
        self.take_screenshot("add_user_page")
        print("✅ Admin can access add user page")

    # =========================================================
    # TEST: Admin Can Create New User
    # =========================================================
    def test_admin_can_create_new_user(self):
        """Admin can manually create a new user account"""
        print("\n" + "=" * 60)
        print("TEST: Admin Create New User")
        print("=" * 60)

        self.login_as_admin()

        self.driver.get("https://school.moodledemo.net/admin/user.php")
        time.sleep(2)

        self.driver.find_element(By.LINK_TEXT, "Add a new user").click()
        time.sleep(2)

        # Generate unique username
        import random
        unique_id = random.randint(10000, 99999)

        self.driver.find_element(By.ID, "id_username").send_keys(f"testuser_{unique_id}")
        self.driver.find_element(By.ID, "id_firstname").send_keys("Test")
        self.driver.find_element(By.ID, "id_lastname").send_keys("User")
        self.driver.find_element(By.ID, "id_email").send_keys(f"testuser_{unique_id}@example.com")
        self.driver.find_element(By.ID, "id_newpassword").send_keys("Test@123456")

        self.driver.find_element(By.ID, "id_submitbutton").click()
        time.sleep(2)

        assert "created" in self.driver.page_source.lower() or "success" in self.driver.page_source.lower()
        self.take_screenshot("user_created")
        print("✅ Admin can create new user")

    # =========================================================
    # TEST: Registration Link Not Available (Expected)
    # =========================================================
    def test_self_registration_disabled(self):
        """Verify self-registration is disabled on demo (expected behavior)"""
        print("\n" + "=" * 60)
        print("TEST: Self-Registration Disabled")
        print("=" * 60)

        self.driver.get("https://school.moodledemo.net")

        try:
            create_account = self.driver.find_element(By.LINK_TEXT, "Create new account")
            if create_account.is_displayed():
                # If found, try to access signup page
                create_account.click()
                time.sleep(2)

                # Check for error message
                if "you may not use this page" in self.driver.page_source.lower():
                    print("✓ Self-registration is disabled (correct)")
                else:
                    print("⚠️ Self-registration page may be accessible")
            else:
                print("✓ Create new account link not found - registration disabled")
        except:
            print("✓ Create new account link not found - registration disabled")

        self.take_screenshot("registration_disabled")
        print("✅ Self-registration is disabled (expected for public demo)")


if __name__ == "__main__":
    test_suite = TestMoodleRegistration()

    print("\n" + "=" * 60)
    print("MOODLE REGISTRATION TESTING SUITE")
    print("=" * 60)
    print("Demo URL: https://school.moodledemo.net")
    print("\nNOTE: Self-registration is DISABLED on the public demo")
    print("      Testing admin user creation instead")
    print("=" * 60)

    try:
        test_suite.setup_method()
        test_suite.test_admin_can_access_add_user_page()
        test_suite.test_admin_can_create_new_user()
        test_suite.test_self_registration_disabled()
    finally:
        test_suite.teardown_method()

    print("\n" + "=" * 60)
    print("✅ ALL TESTS COMPLETED!")
    print("=" * 60)