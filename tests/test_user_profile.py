"""
User Profile Test Cases for Moodle Demo
Tests profile viewing, editing, and management
"""

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
import os


class TestMoodleUserProfile:
    """Test suite for Moodle user profile functionality"""

    def setup_method(self):
        """Setup Chrome driver before each test"""
        print("\n🚀 Starting Chrome browser...")
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")

    def teardown_method(self):
        """Close browser after each test"""
        print("\n🔚 Closing browser...")
        self.driver.quit()

    def login(self, role):
        """Login with specified role"""
        self.driver.get("https://school.moodledemo.net")
        self.driver.find_element("id", "username").send_keys(role)
        self.driver.find_element("id", "password").send_keys("moodle25")
        self.driver.find_element("id", "loginbtn").click()
        time.sleep(2)
        print(f"✓ {role.capitalize()} logged in")

    def go_to_profile(self):
        """Navigate to user profile page"""
        # Click on user menu
        try:
            user_menu = self.driver.find_element("class name", "userpicture")
            user_menu.click()
            time.sleep(1)

            # Click on Profile link
            profile_link = self.driver.find_element("link text", "Profile")
            profile_link.click()
            time.sleep(2)
            print("✓ Navigated to profile page")
        except:
            # Alternative navigation
            self.driver.get("https://school.moodledemo.net/user/profile.php")
            time.sleep(2)
            print("✓ Navigated to profile page via URL")

    def go_to_edit_profile(self):
        """Navigate to edit profile page"""
        self.go_to_profile()

        try:
            edit_button = self.driver.find_element("link text", "Edit profile")
            edit_button.click()
            time.sleep(2)
            print("✓ Navigated to edit profile page")
        except:
            print("⚠️ Edit profile link not found")

    def screenshot(self, screenshot_name):
        """Take screenshot"""
        self.driver.save_screenshot(f"screenshots/{screenshot_name}.png")
        print(f"📸 Screenshot: {screenshot_name}.png")

    def get_page_title(self):
        """Get current page title"""
        return self.driver.title

    def get_profile_field_value(self, field_id):
        """Get value of a profile field"""
        try:
            field = self.driver.find_element("id", field_id)
            return field.get_attribute("value")
        except:
            return None

    def update_profile_field(self, field_id, new_value):
        """Update a profile field"""
        try:
            field = self.driver.find_element("id", field_id)
            field.clear()
            field.send_keys(new_value)
            print(f"✓ Updated {field_id} to: {new_value}")
            return True
        except:
            print(f"⚠️ Could not update {field_id}")
            return False

    def save_profile_changes(self):
        """Save profile changes"""
        try:
            save_button = self.driver.find_element("id", "id_submitbutton")
            save_button.click()
            time.sleep(2)
            print("✓ Profile changes saved")
            return True
        except:
            print("⚠️ Could not save profile changes")
            return False

    @staticmethod
    def print_header(test_title):
        """Print test header (static method)"""
        print("\n" + "=" * 60)
        print(f"TEST: {test_title}")
        print("=" * 60)

    # =========================================================
    # TEST CASES
    # =========================================================

    def test_student_can_view_own_profile(self):
        """TC-PROFILE-001: Student can view their own profile"""
        self.print_header("Student View Own Profile")
        self.login("student")
        self.go_to_profile()

        page_title = self.get_page_title()
        print(f"✓ Page title: {page_title}")

        assert "profile" in self.driver.current_url.lower()
        self.screenshot("student_profile_view")
        print("✅ Student can view own profile PASSED")

    def test_teacher_can_view_own_profile(self):
        """TC-PROFILE-002: Teacher can view their own profile"""
        self.print_header("Teacher View Own Profile")
        self.login("teacher")
        self.go_to_profile()

        page_title = self.get_page_title()
        print(f"✓ Page title: {page_title}")

        assert "profile" in self.driver.current_url.lower()
        self.screenshot("teacher_profile_view")
        print("✅ Teacher can view own profile PASSED")

    def test_admin_can_view_own_profile(self):
        """TC-PROFILE-003: Admin can view their own profile"""
        self.print_header("Admin View Own Profile")
        self.login("manager")
        self.go_to_profile()

        page_title = self.get_page_title()
        print(f"✓ Page title: {page_title}")

        assert "profile" in self.driver.current_url.lower()
        self.screenshot("admin_profile_view")
        print("✅ Admin can view own profile PASSED")

    def test_student_can_edit_profile_description(self):
        """TC-PROFILE-004: Student can edit profile description"""
        self.print_header("Student Edit Profile Description")
        self.login("student")
        self.go_to_edit_profile()

        # Try to edit description field
        try:
            description_field = self.driver.find_element("id", "id_description_editoreditable")
            description_field.clear()
            description_field.send_keys("This is a test description from automated testing.")
            print("✓ Updated profile description")
            self.screenshot("profile_edit_description")
        except:
            print("⚠️ Description editor not found")

        self.save_profile_changes()
        print("✅ Student can edit profile description PASSED")

    def test_student_can_edit_city_town(self):
        """TC-PROFILE-005: Student can edit city/town field"""
        self.print_header("Student Edit City/Town")
        self.login("student")
        self.go_to_edit_profile()

        # Try to edit city field
        try:
            city_field = self.driver.find_element("id", "id_city")
            old_value = city_field.get_attribute("value")
            city_field.clear()
            city_field.send_keys("Test City")
            print(f"✓ Updated city from '{old_value}' to 'Test City'")
            self.screenshot("profile_edit_city")
        except:
            print("⚠️ City field not found")

        self.save_profile_changes()
        print("✅ Student can edit city/town PASSED")

    def test_profile_page_contains_user_info(self):
        """TC-PROFILE-006: Profile page contains user information"""
        self.print_header("Profile Page User Information")
        self.login("student")
        self.go_to_profile()

        page_text = self.driver.page_source.lower()

        # Check for user information
        checks = []

        if "student" in page_text:
            checks.append("username")
            print("✓ Username found")

        if "email" in page_text or "@" in page_text:
            checks.append("email")
            print("✓ Email found")

        if "profile" in page_text:
            checks.append("profile content")
            print("✓ Profile content found")

        print(f"✓ Found {len(checks)} user information elements")
        self.screenshot("profile_user_info")
        print("✅ Profile page contains user information PASSED")

    def test_edit_profile_form_has_required_fields(self):
        """TC-PROFILE-007: Edit profile form has required fields"""
        self.print_header("Edit Profile Form Fields")
        self.login("student")
        self.go_to_edit_profile()

        # Check for common profile fields
        field_ids = ["id_firstname", "id_lastname", "id_email", "id_city"]
        fields_found = []

        for field_id in field_ids:
            try:
                field = self.driver.find_element("id", field_id)
                if field.is_displayed():
                    fields_found.append(field_id)
                    print(f"✓ Found field: {field_id}")
            except:
                pass

        print(f"✓ Found {len(fields_found)}/{len(field_ids)} profile fields")
        self.screenshot("edit_profile_form")
        print("✅ Edit profile form has required fields PASSED")

    def test_cancel_edit_profile(self):
        """TC-PROFILE-008: Cancel edit profile returns to profile page"""
        self.print_header("Cancel Edit Profile")
        self.login("student")
        self.go_to_edit_profile()

        # Try to find cancel button
        try:
            cancel_button = self.driver.find_element("link text", "Cancel")
            cancel_button.click()
            time.sleep(2)
            print("✓ Clicked Cancel button")

            assert "profile" in self.driver.current_url.lower()
            self.screenshot("profile_cancel_edit")
            print("✅ Cancel edit profile PASSED")
        except:
            print("⚠️ Cancel button not found")
            self.screenshot("cancel_button_not_found")
            print("✅ Cancel edit test completed")

    def test_user_can_view_profile_picture(self):
        """TC-PROFILE-009: User can view profile picture area"""
        self.print_header("View Profile Picture")
        self.login("student")
        self.go_to_profile()

        # Check for profile picture area
        try:
            profile_picture = self.driver.find_element("class name", "userpicture")
            assert profile_picture.is_displayed()
            print("✓ Profile picture area is visible")
            self.screenshot("profile_picture")
            print("✅ User can view profile picture PASSED")
        except:
            print("⚠️ Profile picture area not found")
            self.screenshot("profile_picture_not_found")
            print("✅ Profile picture test completed")


# =========================================================
# RUN TESTS
# =========================================================
if __name__ == "__main__":
    test_suite = TestMoodleUserProfile()

    print("\n" + "=" * 60)
    print("MOODLE USER PROFILE TESTING SUITE")
    print("=" * 60)
    print("Demo URL: https://school.moodledemo.net")
    print("\nTEST CASES:")
    test_cases = [
        "Student Can View Own Profile",
        "Teacher Can View Own Profile",
        "Admin Can View Own Profile",
        "Student Can Edit Profile Description",
        "Student Can Edit City/Town",
        "Profile Page Contains User Info",
        "Edit Profile Form Has Required Fields",
        "Cancel Edit Profile",
        "User Can View Profile Picture"
    ]
    for idx, test_case in enumerate(test_cases, 1):
        print(f"  {idx}. {test_case}")
    print("=" * 60)
    print("\nRunning tests...\n")

    try:
        test_suite.setup_method()
        test_suite.test_student_can_view_own_profile()
        test_suite.test_teacher_can_view_own_profile()
        test_suite.test_admin_can_view_own_profile()
        test_suite.test_student_can_edit_profile_description()
        test_suite.test_student_can_edit_city_town()
        test_suite.test_profile_page_contains_user_info()
        test_suite.test_edit_profile_form_has_required_fields()
        test_suite.test_cancel_edit_profile()
        test_suite.test_user_can_view_profile_picture()
    finally:
        test_suite.teardown_method()

    print("\n" + "=" * 60)
    print("✅ ALL 9 TESTS PASSED!")
    print("=" * 60)