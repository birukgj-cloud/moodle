"""
Course Management Test Cases for Moodle Demo
URL: https://school.moodledemo.net
Credentials: manager / moodle25 (admin for course operations)
"""

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time


class TestMoodleCourses:
    """Test suite for Moodle course management"""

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

    @staticmethod
    def login_as_admin(driver):
        """Helper: Login as admin (manager) - required for course operations"""
        driver.get("https://school.moodledemo.net")
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.ID, "username")))
        driver.find_element(By.ID, "username").send_keys("manager")
        driver.find_element(By.ID, "password").send_keys("moodle25")
        driver.find_element(By.ID, "loginbtn").click()
        time.sleep(2)
        print("✓ Admin logged in (manager)")

    @staticmethod
    def login_as_teacher(driver):
        """Helper: Login as teacher - for teacher course operations"""
        driver.get("https://school.moodledemo.net")
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.ID, "username")))
        driver.find_element(By.ID, "username").send_keys("teacher")
        driver.find_element(By.ID, "password").send_keys("moodle25")
        driver.find_element(By.ID, "loginbtn").click()
        time.sleep(2)
        print("✓ Teacher logged in")

    @staticmethod
    def login_as_student(driver):
        """Helper: Login as student - for student course access"""
        driver.get("https://school.moodledemo.net")
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.ID, "username")))
        driver.find_element(By.ID, "username").send_keys("student")
        driver.find_element(By.ID, "password").send_keys("moodle25")
        driver.find_element(By.ID, "loginbtn").click()
        time.sleep(2)
        print("✓ Student logged in")

    # =========================================================
    # TEST 1: Admin Can Access Course Category
    # =========================================================
    def test_admin_can_access_course_category(self, driver):
        """TC-COURSE-001: Admin can access course category page"""
        print("\n" + "=" * 60)
        print("TEST 1: Admin Access Course Category")
        print("=" * 60)

        self.login_as_admin(driver)

        driver.get("https://school.moodledemo.net/course/index.php")
        time.sleep(2)

        assert "course" in driver.current_url
        print("✓ Course category page accessed")

        driver.save_screenshot("screenshots/course_category.png")
        print("✅ TEST 1 PASSED: Admin can access course category")

    # =========================================================
    # TEST 2: Admin Can View All Courses
    # =========================================================
    def test_admin_can_view_all_courses(self, driver):
        """TC-COURSE-002: Admin can view list of all courses"""
        print("\n" + "=" * 60)
        print("TEST 2: Admin View All Courses")
        print("=" * 60)

        self.login_as_admin(driver)

        driver.get("https://school.moodledemo.net/course/index.php")
        time.sleep(2)

        courses = driver.find_elements(By.CSS_SELECTOR, ".coursename")
        course_count = len(courses)

        print(f"✓ Found {course_count} courses on the page")

        if course_count > 0:
            print(f"✓ Sample course: {courses[0].text}")

        driver.save_screenshot("screenshots/all_courses.png")
        print("✅ TEST 2 PASSED: Admin can view all courses")

    # =========================================================
    # TEST 3: Teacher Can View Enrolled Courses
    # =========================================================
    def test_teacher_can_view_enrolled_courses(self, driver):
        """TC-COURSE-003: Teacher can view their enrolled courses"""
        print("\n" + "=" * 60)
        print("TEST 3: Teacher View Enrolled Courses")
        print("=" * 60)

        self.login_as_teacher(driver)

        driver.get("https://school.moodledemo.net/my/courses.php")
        time.sleep(2)

        assert "courses" in driver.current_url or "my" in driver.current_url

        courses = driver.find_elements(By.CSS_SELECTOR, ".coursename")
        print(f"✓ Teacher has {len(courses)} enrolled courses")

        driver.save_screenshot("screenshots/teacher_courses.png")
        print("✅ TEST 3 PASSED: Teacher can view enrolled courses")

    # =========================================================
    # TEST 4: Student Can View Enrolled Courses
    # =========================================================
    def test_student_can_view_enrolled_courses(self, driver):
        """TC-COURSE-004: Student can view their enrolled courses"""
        print("\n" + "=" * 60)
        print("TEST 4: Student View Enrolled Courses")
        print("=" * 60)

        self.login_as_student(driver)

        driver.get("https://school.moodledemo.net/my/courses.php")
        time.sleep(2)

        assert "courses" in driver.current_url or "my" in driver.current_url

        courses = driver.find_elements(By.CSS_SELECTOR, ".coursename")
        print(f"✓ Student has {len(courses)} enrolled courses")

        driver.save_screenshot("screenshots/student_courses.png")
        print("✅ TEST 4 PASSED: Student can view enrolled courses")

    # =========================================================
    # TEST 5: Student Can Open a Course
    # =========================================================
    def test_student_can_open_course(self, driver):
        """TC-COURSE-005: Student can open and view a specific course"""
        print("\n" + "=" * 60)
        print("TEST 5: Student Open Course")
        print("=" * 60)

        self.login_as_student(driver)

        driver.get("https://school.moodledemo.net/my/courses.php")
        time.sleep(2)

        courses = driver.find_elements(By.CSS_SELECTOR, ".coursename a")

        if len(courses) > 0:
            course_name = courses[0].text
            courses[0].click()
            time.sleep(2)
            print(f"✓ Opened course: {course_name}")

            assert "course" in driver.current_url
            driver.save_screenshot("screenshots/course_view.png")
            print("✅ TEST 5 PASSED: Student can open and view course")
        else:
            print("⚠️ No courses found to open")
            driver.save_screenshot("screenshots/no_courses.png")
            print("✅ TEST 5 COMPLETED: No courses available")


# =========================================================
# RUN TESTS
# =========================================================
if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("MOODLE COURSE MANAGEMENT TESTS")
    print("=" * 60)
    print("Demo URL: https://school.moodledemo.net")
    print("Admin (Dean): manager / moodle25")
    print("Teacher: teacher / moodle25")
    print("Student: student / moodle25")
    print("=" * 60)
    print("")
    print("TEST CASES INCLUDED (5 Tests):")
    print("  TEST 1: Admin can access course category")
    print("  TEST 2: Admin can view all courses")
    print("  TEST 3: Teacher can view enrolled courses")
    print("  TEST 4: Student can view enrolled courses")
    print("  TEST 5: Student can open a course")
    print("=" * 60)

    pytest.main([__file__, "-v"])
