from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    LOGIN_LINK = (By.ID, "login2")
    USER_INPUT = (By.ID, "loginusername")
    PASS_INPUT = (By.ID, "loginpassword")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Log in']")
    WELCOME_MSG = (By.ID, "nameofuser")

    def login_user(self, username, password):
        self.click_element(self.LOGIN_LINK)
        self.type_text(self.USER_INPUT, username)
        self.type_text(self.PASS_INPUT, password)
        self.click_element(self.LOGIN_BUTTON)

    def get_welcome_text(self):
        return self.wait_for_element(self.WELCOME_MSG).text