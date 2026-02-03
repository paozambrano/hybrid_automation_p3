from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time
from selenium.common.exceptions import UnexpectedAlertPresentException

class LoginPage(BasePage):
    LOGIN_LINK = (By.ID, "login2")
    USER_INPUT = (By.ID, "loginusername")
    PASS_INPUT = (By.ID, "loginpassword")
    LOGIN_BUTTON = (By.XPATH, "//button[@onclick='logIn()']")
    WELCOME_MSG = (By.ID, "nameofuser")

    def login_user(self, username, password):

        time.sleep(3)
        self.click_element(self.LOGIN_LINK)
        print("Clic realizado en el link de Login...")
        time.sleep(2)

        
        self.type_text(self.USER_INPUT, username)
        self.type_text(self.PASS_INPUT, password)
        self.click_element(self.LOGIN_BUTTON)

    def get_welcome_text(self):
        try:
            return self.wait_for_element(self.WELCOME_MSG).text
        except UnexpectedAlertPresentException:
            alert = self.driver.switch_to.alert
            alert_text = alert.text
            alert.accept()
            assert False, f"La web mostró una alerta: {alert_text}"