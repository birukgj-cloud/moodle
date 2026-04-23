"""
Dashboard Page Object for Moodle Demo
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class DashboardPage(BasePage):
    """Page Object for Moodle Dashboard"""

    # Locators
    DASHBOARD_TITLE = (By.CSS_SELECTOR, "h1")
    MY_COURSES_SECTION = (By.CSS_SELECTOR, ".my-courses")
    COURSE_LINKS = (By.CSS_SELECTOR, ".course name a")
    SITE_ADMIN_LINK = (By.LINK_TEXT, "Site administration")
    MY_PROFILE_LINK = (By.LINK_TEXT, "My profile")
    CALENDAR_LINK = (By.LINK_TEXT, "Calendar")
    PRIVATE_FILES_LINK = (By.LINK_TEXT, "Private files")

    def __init__(self, driver):
        super().__init__(driver)

    def is_dashboard_displayed(self):
        """Check if dashboard is displayed"""
        return self.is_element_visible(self.MY_COURSES_SECTION, timeout=10)

    def get_dashboard_title(self):
        """Get dashboard title"""
        return self.get_text(self.DASHBOARD_TITLE)

    def get_course_list(self):
        """Get list of enrolled courses"""
        courses = self.find_elements(self.COURSE_LINKS)
        return [course.text for course in courses] if courses else []

    def click_course(self, course_name):
        """Click on a specific course"""
        course_links = self.find_elements(self.COURSE_LINKS)
        for course in course_links:
            if course_name.lower() in course.text.lower():
                course.click()
                print(f"✓ Clicked on course: {course_name}")
                return True
        print(f"✗ Course not found: {course_name}")
        return False

    def click_site_administration(self):
        """Click Site Administration link (Admin only)"""
        if self.click(self.SITE_ADMIN_LINK):
            print("✓ Clicked Site Administration")
            return True
        return False

    def is_site_admin_visible(self):
        """Check if Site Administration link is visible (Admin only)"""
        return self.is_element_visible(self.SITE_ADMIN_LINK, timeout=2)

    def click_my_profile(self):
        """Click My Profile link"""
        self.click(self.MY_PROFILE_LINK)
        print("✓ Clicked My Profile")
        return self

    def get_welcome_message(self):
        """Get welcome message text"""
        try:
            welcome = self.driver.find_element(By.CSS_SELECTOR, ".welcome")
            return welcome.text
        except:
            return None