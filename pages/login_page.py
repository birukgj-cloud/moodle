"""
Login Page Object for Moodle Demo
URL: https://school.moodledemo.net
Credentials: student/moodle, teacher/moodle, manager/moodle
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object for Moodle Login Page"""

    # Locators
    USERNAME_FIELD = (By.ID, "username")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "loginbtn")
    ERROR_MESSAGE = (By.CLASS_NAME, "alert-danger")
    USER_MENU = (By.CLASS_NAME, "userpicture")
    LOGOUT_LINK = (By.LINK_TEXT, "Log out")
    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Forgotten your username or password?")

    # URLs
    BASE_URL = "https://school.moodledemo.net"

    # Credentials for different roles
    CREDENTIALS = {
        "admin": {"username": "manager", "password": "moodle"},
        "teacher": {"username": "teacher", "password": "moodle"},
        "student": {"username": "student", "password": "moodle"},
        "parent": {"username": "parent", "password": "moodle"}
    }

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        """Open Moodle login page"""
        self.driver.get(self.BASE_URL)
        print("✓ Opened Moodle login page")
        return self

    def enter_username(self, username):
        """Enter username"""
        self.enter_text(self.USERNAME_FIELD, username)
        print(f"✓ Entered username: {username}")
        return self

    def enter_password(self, password):
        """Enter password"""
        self.enter_text(self.PASSWORD_FIELD, password)
        print("✓ Entered password")
        return self

    def click_login(self):
        """Click login button"""
        self.click(self.LOGIN_BUTTON)
        print("✓ Clicked login button")
        return self

    def login(self, username, password):
        """Complete login flow"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return self

    def login_as(self, role):
        """Login using predefined role credentials"""
        if role in self.CREDENTIALS:
            creds = self.CREDENTIALS[role]
            self.login(creds["username"], creds["password"])
            print(f"✓ Logged in as {role}")
            return True
        else:
            print(f"✗ Role '{role}' not found")
            return False

    def get_error_message(self):
        """Get error message when login fails"""
        return self.get_text(self.ERROR_MESSAGE)

    def is_login_successful(self):
        """Check if login was successful"""
        return self.is_element_visible(self.USER_MENU, timeout=5)

    def is_logged_in(self):
        """Check if user is logged in"""
        return self.is_login_successful()

    def logout(self):
        """Logout from Moodle"""
        try:
            # Click user menu
            user_menu = self.find_element(self.USER_MENU)
            if user_menu:
                user_menu.click()

                # Click logout link
                logout_btn = self.find_element(self.LOGOUT_LINK)
                if logout_btn:
                    logout_btn.click()
                    print("✓ Logged out successfully")
                    return True
            return False
        except Exception as e:
            print(f"✗ Logout failed: {e}")
            return False

    def is_login_page(self):
        """Check if current page is login page"""
        return "login" in self.get_current_url().lower()

    def go_to_forgot_password(self):
        """Navigate to forgot password page"""
        self.click(self.FORGOT_PASSWORD_LINK)
        print("✓ Navigated to forgot password page")
        return self