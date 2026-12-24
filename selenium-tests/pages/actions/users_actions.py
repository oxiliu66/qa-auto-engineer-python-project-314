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
        # self.blur()
        # button = self.wait.until(
        #     EC.element_to_be_clickable(UsersLocators.SAVE_BUTTON)
        # )
        # print("disabled:", button.get_attribute("disabled"))
        # ActionChains(self.driver).move_to_element(button).pause(0.2).click().perform()
        # print("Кликнут Save")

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
