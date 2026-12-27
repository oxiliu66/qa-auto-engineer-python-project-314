from time import sleep

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.locators.users_locators import UsersLocators
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

from tests.conftest import driver


class UsersActions:
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(self.driver, 10)

    def blur(self):
        self.driver.find_element(*UsersLocators.BODY).click()

    def open_users(self):
        self.driver.get(f"{self.base_url}#/users")

    def open_create_user(self):
        self.driver.find_element(*UsersLocators.CREATE_BUTTON).click()

    def fill_email(self, email):
        self.driver.find_element(*UsersLocators.EMAIL_INPUT).send_keys(email)

    def fill_firstname(self, firstname):
        self.driver.find_element(*UsersLocators.FIRSTNAME_INPUT).send_keys(firstname)

    def fill_lastname(self, lastname):
        self.driver.find_element(*UsersLocators.LASTNAME_INPUT).send_keys(lastname)

    def save_new_user(self):
        self.driver.find_element(*UsersLocators.LASTNAME_INPUT).send_keys(Keys.ENTER)

    def find_row_by_email(self, email):
        return self.wait.until(
            EC.presence_of_element_located(UsersLocators.row_by_email(email))
        )

    def get_rows(self):
        return self.driver.find_elements(*UsersLocators.ROWS)

    def row_count(self):
        return len(self.get_rows())


    def get_user_data(self, email):
        row = self.find_row_by_email(email)
        return {
            "email": row.find_element(By.CSS_SELECTOR, UsersLocators.EMAIL_CELL).text,
            "first_name": row.find_element(By.CSS_SELECTOR, UsersLocators.FIRST_NAME_CELL).text,
            "last_name": row.find_element(By.CSS_SELECTOR, UsersLocators.LAST_NAME_CELL).text,
        }

    def wait_for_list_loaded(self):
        self.wait.until(
            EC.presence_of_element_located(UsersLocators.ROWS)
        )

    def read_email(self):
        return self.driver.find_element(*UsersLocators.EMAIL_INPUT).get_attribute("value")

    def read_firstname(self):
        return self.driver.find_element(*UsersLocators.FIRSTNAME_INPUT).get_attribute("value")

    def read_lastname(self):
        return self.driver.find_element(*UsersLocators.LASTNAME_INPUT).get_attribute("value")

    def open_edit(self, email):
        row = self.find_row_by_email(email)
        row.click()

    def select_user(self, email):
        row = self.find_row_by_email(email)
        row.find_element(*UsersLocators.SELECT_ONE).click()

    def select_all_users(self):
        self.driver.find_element(*UsersLocators.SELECT_ALL).click()

    def delete(self):
        self.wait.until(
            EC.visibility_of_element_located(UsersLocators.DELETE_BUTTON)
        ).click()
        sleep(1)

    def fill_user(self, email, firstname, lastname):
        self.fill_email(email)
        # self.blur()
        self.fill_firstname(firstname)
        # self.blur()
        self.fill_lastname(lastname)
        # self.blur()

    def clear_email(self):
        field = self.driver.find_element(*UsersLocators.EMAIL_INPUT)
        field.clear()

    def get_snackbar_text(self):
        return self.wait.until(
            EC.visibility_of_element_located(UsersLocators.SNACKBAR)
        ).text


    def is_user_present(self, email):
        return bool(self.driver.find_elements(*UsersLocators.row_by_email(email)))

    def go_to_users(self):
        self.driver.get(f"{self.base_url}#/users")

    def is_empty(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(UsersLocators.EMPTY_PAGE)
            )
            return True
        except TimeoutException:
            return False

    def fill_email_for_edit(self, email):
        field = self.driver.find_element(*UsersLocators.EMAIL_INPUT)
        field.click()
        ActionChains(self.driver).key_down(Keys.COMMAND).send_keys('a').key_up(Keys.COMMAND).perform()
        field.send_keys(Keys.DELETE)
        field.send_keys(email)