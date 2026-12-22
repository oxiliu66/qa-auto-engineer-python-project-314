from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.locators.login_locators import LoginLocators
from selenium.webdriver.common.by import By

class LoginActions:
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(self.driver, 10)

    def blur(self):
        self.driver.find_element(*LoginLocators.BODY).click()

    def open(self):
        self.driver.get(self.base_url)

    def fill_username(self, username):
        self.driver.find_element(*LoginLocators.USERNAME).send_keys(username)

    def fill_password(self, password):
        self.driver.find_element(*LoginLocators.PASSWORD).send_keys(password)

    def submit(self):
        self.driver.find_element(*LoginLocators.SUBMIT_BUTTON).click()

    def login(self, username, password):
        self.wait.until(EC.visibility_of_element_located(LoginLocators.USERNAME))
        self.fill_username(username)
        self.fill_password(password)
        self.blur()
        self.submit()


