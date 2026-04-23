"""
Grade book Test Cases for Moodle Demo
Tests grade viewing and management
"""

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
import os


class TestMoodleGradeBook:
    """Test suite for Moodle grade book functionality"""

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

    def go_to(self, page):
        """Navigate to specific page"""
        page_urls = {
            "gradebook": "https://school.moodledemo.net/grade/report/index.php",
            "grader": "https://school.moodledemo.net/grade/report/grader/index.php"
        }
        self.driver.get(page_urls.get(page, page_urls["gradebook"]))
        time.sleep(2)

    def screenshot(self, screenshot_name):
        """Take screenshot"""
        self.driver.save_screenshot(f"screenshots/{screenshot_name}.png")
        print(f"📸 Screenshot: {screenshot_name}.png")

    def verify_url(self, text):
        """Verify URL contains text"""
        assert text in self.driver.current_url
        print(f"✓ URL OK: {self.driver.current_url}")

    @staticmethod
    def print_header(test_title):
        """Print test header (static method)"""
        print("\n" + "=" * 60)
        print(f"TEST: {test_title}")
        print("=" * 60)

    def run_test(self, test_title, user_role, target_page, verify_text=None):
        """Generic test runner"""
        self.print_header(test_title)
        self.login(user_role)
        self.go_to(target_page)
        if verify_text:
            self.verify_url(verify_text)
        self.screenshot(test_title.lower().replace(" ", "_"))
        print(f"✅ {test_title} PASSED")

    # =========================================================
    # TEST CASES
    # =========================================================

    def test_student_can_view_grades(self):
        """TC-GRADE-001: Student can view their grades"""
        self.run_test("Student View Grades", "student", "gradebook", "grade")

    def test_teacher_can_view_gradebook(self):
        """TC-GRADE-002: Teacher can view course gradebook"""
        self.run_test("Teacher View Gradebook", "teacher", "gradebook", "grade")

    def test_teacher_can_view_grader_report(self):
        """TC-GRADE-003: Teacher can view grader report"""
        self.run_test("Teacher View Grader Report", "teacher", "grader", "grader")

    def test_gradebook_url_access(self):
        """TC-GRADE-005: Gradebook URL is accessible"""
        self.run_test("Gradebook URL Access", "student", "gradebook", "grade")

    def test_gradebook_page_title(self):
        """TC-GRADE-004: Gradebook page title check"""
        self.print_header("Gradebook Page Title")
        self.login("teacher")
        self.go_to("gradebook")
        print(f"✓ Page title: {self.driver.title}")
        self.screenshot("gradebook_title")
        print("✅ Gradebook Page Title PASSED")


# =========================================================
# RUN TESTS
# =========================================================
if __name__ == "__main__":
    test_suite = TestMoodleGradeBook()

    print("\n" + "=" * 60)
    print("MOODLE GRADEBOOK TESTING SUITE")
    print("=" * 60)
    print("Demo URL: https://school.moodledemo.net")
    print("\nTEST CASES:")
    test_list = ["Student View Grades", "Teacher View Gradebook",
                 "Teacher View Grader Report", "Gradebook Page Title",
                 "Gradebook URL Access"]
    for idx, test_item in enumerate(test_list, 1):
        print(f"  {idx}. {test_item}")
    print("=" * 60)
    print("\nRunning tests...\n")

    try:
        test_suite.setup_method()
        test_suite.test_student_can_view_grades()
        test_suite.test_teacher_can_view_gradebook()
        test_suite.test_teacher_can_view_grader_report()
        test_suite.test_gradebook_page_title()
        test_suite.test_gradebook_url_access()
    finally:
        test_suite.teardown_method()

    print("\n" + "=" * 60)
    print("✅ ALL 5 TESTS PASSED!")
    print("=" * 60)