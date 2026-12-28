from time import sleep

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.locators.labels_locators import LabelsLocators
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

class LabelsActions:

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(self.driver, 10)

    def blur(self):
        self.driver.find_element(*LabelsLocators.BODY).click()

    def open(self):
        self.driver.get(f"{self.base_url}#/labels")

    def open_create_labels(self):
        self.wait.until(
            EC.element_to_be_clickable(LabelsLocators.CREATE_BUTTON)
        ).click()

    def fill_name(self, name):
        self.driver.find_element(*LabelsLocators.NAME_INPUT).send_keys(name)

    def save_button(self):
        self.wait.until(
            EC.element_to_be_clickable(LabelsLocators.SAVE_BUTTON)
        ).click()

    def go_to_labels(self):
        self.driver.get(f"{self.base_url}#/labels")
        self.wait.until(
            EC.presence_of_element_located(LabelsLocators.ROW)
        )

    def find_row_by_name(self, name):
        return self.wait.until(
            EC.presence_of_element_located(LabelsLocators.row_by_name(name))
        )

    def open_edit_row_by_name(self, name):
        row = self.find_row_by_name(name)
        row.click()

    def get_status_data(self, name):
        row = self.find_row_by_name(name)
        return {
            'id': row.find_element(By.CSS_SELECTOR, LabelsLocators.ID_CELL).text,
            'name': row.find_element(By.CSS_SELECTOR, LabelsLocators.NAME_CELL).text,
            'createdAt': row.find_element(By.CSS_SELECTOR, LabelsLocators.CREATED_AT_CELL).text
        }

    def get_row(self):
        return self.driver.find_elements(*LabelsLocators.ROW)

    def count_row(self):
        self.wait.until(
            EC.presence_of_element_located(LabelsLocators.ROW)
        )
        return len(self.get_row())

    def is_label_present(self, name):
        return bool(self.driver.find_elements(*LabelsLocators.row_by_name(name)))

    def is_empty(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(LabelsLocators.EMPTY_PAGE)
            )
            return True
        except TimeoutException:
            return False

    def read_name(self):
        return self.driver.find_element(*LabelsLocators.NAME_INPUT).get_attribute("value")

    def get_snackbar_text(self):
        return self.wait.until(
            EC.visibility_of_element_located(LabelsLocators.SNACKBAR)
        ).text

    def select_all(self):
        self.driver.find_element(*LabelsLocators.SELECT_ALL).click()

    def select_row_by_name(self,name):
        row = self.find_row_by_name(name)
        row.find_element(*LabelsLocators.SELECT_ROW).click()

    def delete_button(self):
        self.wait.until(
            EC.element_to_be_clickable(LabelsLocators.DELETE_BUTTON)
        ).click()

    def go_to_create_labels(self):
        self.driver.get(f"{self.base_url}#/labels/create")

    def fill_name_for_edit(self, name):
        field = self.driver.find_element(*LabelsLocators.NAME_INPUT)
        field.click()
        ActionChains(self.driver).key_down(Keys.COMMAND).send_keys('a').key_up(Keys.COMMAND).perform()
        field.send_keys(Keys.DELETE)
        field.send_keys(name)

