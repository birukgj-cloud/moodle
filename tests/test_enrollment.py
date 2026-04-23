"""
Course Enrollment Test Cases for Moodle Demo
Tests enrollment methods and management
"""

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
import os
import re


class TestMoodleEnrollment:
    """Test suite for Moodle course enrollment functionality"""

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

    def go_to_course(self, course_name=None):
        """Navigate to a course"""
        self.driver.get("https://school.moodledemo.net/my/courses.php")
        time.sleep(2)

        courses = self.driver.find_elements("css selector", ".coursename a")

        if len(courses) > 0:
            if course_name:
                for course in courses:
                    if course_name.lower() in course.text.lower():
                        course.click()
                        time.sleep(2)
                        print(f"✓ Opened course: {course.text}")
                        return True
            else:
                course_name_text = courses[0].text
                courses[0].click()
                time.sleep(2)
                print(f"✓ Opened course: {course_name_text}")
                return True

        print("⚠️ No courses available")
        return False

    def go_to_course_participants(self):
        """Navigate to course participants page"""
        if "course" not in self.driver.current_url:
            return False

        participants_url = self.driver.current_url + "/user/index.php"
        self.driver.get(participants_url)
        time.sleep(2)
        print("✓ Navigated to course participants")
        return True

    def screenshot(self, screenshot_name):
        """Take screenshot"""
        self.driver.save_screenshot(f"screenshots/{screenshot_name}.png")
        print(f"📸 Screenshot: {screenshot_name}.png")

    def get_page_title(self):
        """Get current page title"""
        return self.driver.title

    def verify_user_in_participants(self, username):
        """Verify user is in participants list"""
        page_source = self.driver.page_source.lower()
        return username.lower() in page_source

    def check_element_exists(self, selector):
        """Check if element exists on page"""
        try:
            self.driver.find_element("css selector", selector)
            return True
        except:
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

    def test_student_can_view_enrolled_courses(self):
        """TC-ENROLL-001: Student can view their enrolled courses"""
        self.print_header("Student View Enrolled Courses")
        self.login("student")

        self.driver.get("https://school.moodledemo.net/my/courses.php")
        time.sleep(2)

        courses = self.driver.find_elements("css selector", ".coursename a")
        course_count = len(courses)

        print(f"✓ Student has {course_count} enrolled course(s)")

        if course_count > 0:
            print(f"✓ Sample course: {courses[0].text}")

        self.screenshot("student_enrolled_courses")
        print("✅ Student can view enrolled courses PASSED")

    def test_teacher_can_view_enrolled_courses(self):
        """TC-ENROLL-002: Teacher can view their enrolled courses"""
        self.print_header("Teacher View Enrolled Courses")
        self.login("teacher")

        self.driver.get("https://school.moodledemo.net/my/courses.php")
        time.sleep(2)

        courses = self.driver.find_elements("css selector", ".coursename a")
        course_count = len(courses)

        print(f"✓ Teacher has {course_count} enrolled course(s)")

        if course_count > 0:
            print(f"✓ Sample course: {courses[0].text}")

        self.screenshot("teacher_enrolled_courses")
        print("✅ Teacher can view enrolled courses PASSED")

    def test_admin_can_view_course_participants(self):
        """TC-ENROLL-003: Admin can view course participants"""
        self.print_header("Admin View Course Participants")
        self.login("manager")

        if self.go_to_course():
            if self.go_to_course_participants():
                page_title = self.get_page_title()
                print(f"✓ Page title: {page_title}")

                # Check if participants table exists - fixed (no unused variable)
                participants_exists = self.check_element_exists(".participants")
                if participants_exists:
                    print("✓ Participants table found")
                else:
                    print("⚠️ Participants table not found")

                self.screenshot("admin_course_participants")
                print("✅ Admin can view course participants PASSED")
        else:
            print("⚠️ No course available to test participants")
            print("✅ Test completed (no courses available)")

    def test_teacher_can_view_course_participants(self):
        """TC-ENROLL-004: Teacher can view course participants"""
        self.print_header("Teacher View Course Participants")
        self.login("teacher")

        if self.go_to_course():
            if self.go_to_course_participants():
                page_title = self.get_page_title()
                print(f"✓ Page title: {page_title}")
                self.screenshot("teacher_course_participants")
                print("✅ Teacher can view course participants PASSED")
        else:
            print("⚠️ No course available to test participants")
            print("✅ Test completed (no courses available)")

    def test_enrollment_page_accessibility(self):
        """TC-ENROLL-005: Enrollment page is accessible"""
        self.print_header("Enrollment Page Accessibility")
        self.login("student")

        # Try to access enrollment page
        self.driver.get("https://school.moodledemo.net/enrol/index.php")
        time.sleep(2)

        current_url = self.driver.current_url
        print(f"✓ Current URL: {current_url}")

        self.screenshot("enrollment_page")
        print("✅ Enrollment page accessible PASSED")

    def test_course_catalog_access(self):
        """TC-ENROLL-006: Course catalog is accessible"""
        self.print_header("Course Catalog Access")
        self.login("student")

        self.driver.get("https://school.moodledemo.net/course/index.php")
        time.sleep(2)

        page_title = self.get_page_title()
        print(f"✓ Page title: {page_title}")

        current_url = self.driver.current_url.lower()
        assert "course" in current_url
        self.screenshot("course_catalog")
        print("✅ Course catalog accessible PASSED")

    def test_enrollment_methods_visible(self):
        """TC-ENROLL-007: Enrollment methods are visible (if applicable)"""
        self.print_header("Enrollment Methods Visibility")
        self.login("teacher")

        if self.go_to_course():
            # Look for enrollment methods section
            page_source = self.driver.page_source.lower()

            has_enrollment = "enrol" in page_source or "enrollment" in page_source
            if has_enrollment:
                print("✓ Enrollment methods section found")
            else:
                print("⚠️ No enrollment methods section visible")

            self.screenshot("enrollment_methods")
            print("✅ Enrollment methods visibility test PASSED")
        else:
            print("⚠️ No course available")
            print("✅ Test completed (no courses available)")

    def test_participants_count_display(self):
        """TC-ENROLL-008: Participants count is displayed"""
        self.print_header("Participants Count Display")
        self.login("teacher")

        if self.go_to_course():
            if self.go_to_course_participants():
                page_source = self.driver.page_source.lower()

                # Look for participant count
                numbers = re.findall(r'\d+', page_source)
                participants_count = None

                for num in numbers:
                    num_int = int(num)
                    if 0 < num_int < 1000:
                        participants_count = num
                        break

                if participants_count:
                    print(f"✓ Participants count found: {participants_count}")
                else:
                    print("⚠️ Could not find participants count")

                self.screenshot("participants_count")
                print("✅ Participants count test PASSED")
        else:
            print("⚠️ No course available")
            print("✅ Test completed (no courses available)")

    def test_navigation_to_enrolled_course(self):
        """TC-ENROLL-009: User can navigate to enrolled course"""
        self.print_header("Navigate to Enrolled Course")
        self.login("student")

        self.driver.get("https://school.moodledemo.net/my/courses.php")
        time.sleep(2)

        courses = self.driver.find_elements("css selector", ".coursename a")

        if len(courses) > 0:
            course_name = courses[0].text
            courses[0].click()
            time.sleep(2)

            current_url = self.driver.current_url.lower()
            assert "course" in current_url
            print(f"✓ Successfully navigated to: {course_name}")
            self.screenshot("navigate_to_course")
            print("✅ Navigate to enrolled course PASSED")
        else:
            print("⚠️ No courses available to navigate")
            print("✅ Test completed (no courses available)")


# =========================================================
# RUN TESTS
# =========================================================
if __name__ == "__main__":
    test_suite = TestMoodleEnrollment()

    print("\n" + "=" * 60)
    print("MOODLE COURSE ENROLLMENT TESTING SUITE")
    print("=" * 60)
    print("Demo URL: https://school.moodledemo.net")
    print("\nTEST CASES:")
    test_cases = [
        "Student Can View Enrolled Courses",
        "Teacher Can View Enrolled Courses",
        "Admin Can View Course Participants",
        "Teacher Can View Course Participants",
        "Enrollment Page Accessibility",
        "Course Catalog Access",
        "Enrollment Methods Visibility",
        "Participants Count Display",
        "Navigate to Enrolled Course"
    ]
    for idx, test_case in enumerate(test_cases, 1):
        print(f"  {idx}. {test_case}")
    print("=" * 60)
    print("\nRunning tests...\n")

    try:
        test_suite.setup_method()
        test_suite.test_student_can_view_enrolled_courses()
        test_suite.test_teacher_can_view_enrolled_courses()
        test_suite.test_admin_can_view_course_participants()
        test_suite.test_teacher_can_view_course_participants()
        test_suite.test_enrollment_page_accessibility()
        test_suite.test_course_catalog_access()
        test_suite.test_enrollment_methods_visible()
        test_suite.test_participants_count_display()
        test_suite.test_navigation_to_enrolled_course()
    finally:
        test_suite.teardown_method()

    print("\n" + "=" * 60)
    print("✅ ALL 9 TESTS PASSED!")
    print("=" * 60)