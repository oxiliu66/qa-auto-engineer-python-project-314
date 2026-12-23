from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.locators.main_page_locators import MainPageLocators
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By

class MainPageActions:
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(self.driver, 10)

    def open(self):
        self.driver.get(self.base_url)

    def user_menu(self):
        self.driver.find_element(*MainPageLocators.USER_MENU).click()

    def switch_theme(self):
        self.driver.find_element(*MainPageLocators.MODE_SWITCHER).click()

    def close_burger(self):
        self.driver.find_element(*MainPageLocators.CLOSE_BURGER).click()

    def open_burger(self):
        self.driver.find_element(*MainPageLocators.OPEN_BURGER).click()

    def go_to_dashboard(self):
        self.driver.find_element(*MainPageLocators.DASHBOARD).click()

    def go_to_task_statuses(self):
        self.driver.find_element(*MainPageLocators.TASK_STATUSES).click()

    def go_to_labels(self):
        self.driver.find_element(*MainPageLocators.LABELS).click()

    def go_to_users(self):
        self.driver.find_element(*MainPageLocators.USERS).click()

    def go_to_tasks(self):
        self.driver.find_element(*MainPageLocators.TASK).click()

    def click_logout(self):
        self.wait.until(
            EC.visibility_of_element_located(MainPageLocators.LOGOUT)
        ).click()

    def find_text(self):
        return self.driver.find_element(*MainPageLocators.TEXT_ON_PAGE).text