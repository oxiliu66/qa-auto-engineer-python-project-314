from time import sleep

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.locators.statuses_locators import StatusLocators
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By



class StatusesActions:
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(self.driver, 10)

    def blur(self):
        self.driver.find_element(*StatusLocators.BODY).click()

    def open(self):
        self.driver.get(f"{self.base_url}#/task_statuses")

    def open_create_statuses(self):
        self.driver.find_element(*StatusLocators.CREATE_BUTTON).click()

    def fill_name(self, name):
        self.driver.find_element(*StatusLocators.NAME_INPUT).send_keys(name)

    def fill_slug(self, slug):
        self.driver.find_element(*StatusLocators.SLUG_INPUT).send_keys(slug)

    def save_button(self):
        self.wait.until(
            EC.element_to_be_clickable(StatusLocators.SAVE_BUTTON)
        ).click()

    def delete_button(self):
        self.wait.until(
            EC.element_to_be_clickable(StatusLocators.DELETE_BUTTON)
        ).click()
        sleep(0.5)

    def select_all(self):
        self.driver.find_element(*StatusLocators.SELECT_ALL).click()

    def find_row_by_slug(self, slug):
        return self.wait.until(
            EC.presence_of_element_located(StatusLocators.row_by_slug(slug))
        )

    def select_row_by_slug(self,slug):
        row = self.find_row_by_slug(slug)
        row.find_element(*StatusLocators.SELECT_ROW).click()


    def go_to_statuses(self):
        self.driver.get(f"{self.base_url}#/task_statuses")

    def fill_status(self, name, slug):
        self.fill_name(name)
        self.fill_slug(slug)

    def delete_row(self, slug):
        self.select_row_by_slug(slug)
        self.delete_button()

    def open_edit_row_by_slug(self, slug):
        row = self.find_row_by_slug(slug)
        row.click()

    def get_status_data(self, slug):
        row = self.find_row_by_slug(slug)
        return {
            'name': row.find_element(By.CSS_SELECTOR, StatusLocators.NAME_CELL).text,
            'slug': row.find_element(By.CSS_SELECTOR, StatusLocators.SLUG_CELL).text,
        }

    def get_row(self):
        return self.driver.find_elements(*StatusLocators.ROW)

    def count_row(self):
        return len(self.get_row())

    def is_status_present(self, slug):
        return bool(self.driver.find_elements(*StatusLocators.row_by_slug(slug)))

    def is_empty(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(StatusLocators.EMPTY_PAGE)
            )
            return True
        except TimeoutException:
            return False

    def read_name(self):
        return self.driver.find_element(*StatusLocators.NAME_INPUT).get_attribute("value")

    def read_slug(self):
        return self.driver.find_element(*StatusLocators.SLUG_INPUT).get_attribute("value")

    def get_snackbar_text(self):
        return self.wait.until(
            EC.visibility_of_element_located(StatusLocators.SNACKBAR)
        ).text

    def fill_name_for_edit(self, name):
        field = self.driver.find_element(*StatusLocators.NAME_INPUT)
        field.click()
        ActionChains(self.driver).key_down(Keys.COMMAND).send_keys('a').key_up(Keys.COMMAND).perform()
        field.send_keys(Keys.DELETE)
        field.send_keys(name)
