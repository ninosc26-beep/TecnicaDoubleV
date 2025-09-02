from selenium.webdriver.common.by import By
class LoginPage():
    USERNAME_INPUT="username"
    PASSWORD_INPUT="password"
    LOGIN_BTN ="#app > div.orangehrm-login-layout > div > div.orangehrm-login-container > div > div.orangehrm-login-slot > div.orangehrm-login-form > form > div.oxd-form-actions.orangehrm-login-action > button"
    WELCOME_USER_LABEL = "#app > div.oxd-layout.orangehrm-upgrade-layout > div.oxd-layout-navigation > aside > nav"

    def __init__(self, driver):
        self.driver = driver


    def login_in_app(self, username,password):
        username_input = self.driver.find_element(By.NAME, self.USERNAME_INPUT)
        username_input.send_keys(username)

        pssword_input = self.driver.find_element(By.NAME, value=self.PASSWORD_INPUT)
        pssword_input.send_keys(password)

        Btn_log = self.driver.find_element(By.CSS_SELECTOR, value=self.LOGIN_BTN)
        Btn_log.click()

    def is_login_successful(self):
        welcome_user_label = self.driver.find_element(By.CSS_SELECTOR,value=self.WELCOME_USER_LABEL).is_displayed()
        return welcome_user_label

