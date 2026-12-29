from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from pages.locators.tasks_locators import TasksLocators
from selenium.webdriver.common.keys import Keys

import logging


class TasksActions:
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, 10)

    def _close_listbox(self):
        self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)

    def open_tasks(self):
        self.driver.get(f"{self.base_url}#/tasks")

    def open_create(self):
        self.driver.get(f"{self.base_url}#/tasks/create")

    def fill_title(self, title):
        self.driver.find_element(*TasksLocators.TITLE_INPUT).send_keys(title)

    def fill_content(self, content):
        self.driver.find_element(*TasksLocators.CONTENT_INPUT).send_keys(content)

    def select_status(self, text):
        el = self.wait.until(
            EC.element_to_be_clickable(TasksLocators.STATUS_SELECT)
        )
        el.click()


        self.wait.until(
            EC.element_to_be_clickable(TasksLocators.option_by_text(text))
        ).click()

    def select_assignee(self, text):
        el = self.wait.until(
            EC.element_to_be_clickable(TasksLocators.ASSIGNEE_SELECT)
        )
        ActionChains(self.driver).move_to_element(el).click().perform()
        self.wait.until(
            EC.element_to_be_clickable(TasksLocators.option_by_text(text))
        ).click()
        self._close_listbox()

    def select_label(self, text):
        el = self.wait.until(
            EC.element_to_be_clickable(TasksLocators.LABEL_SELECT)
        )
        el.click()
        self.wait.until(
            EC.element_to_be_clickable(TasksLocators.option_by_text(text))
        ).click()
        self._close_listbox()

    def save(self):
        self.wait.until(
            EC.element_to_be_clickable(TasksLocators.SAVE_BUTTON)
        ).click()

    def is_task_present(self, title):
        return bool(self.driver.find_elements(*TasksLocators.card_by_title(title)))

    def get_task_column_id(self, title):
        card = self.driver.find_element(*TasksLocators.card_by_title(title))
        column = card.find_element(By.XPATH, "./ancestor::div[@data-rfd-droppable-id][1]")
        return column.get_attribute("data-rfd-droppable-id")

    def move_task_to_column(self, title, status_id):
        card = self.driver.find_element(*TasksLocators.card_by_title(title))
        column = self.driver.find_element(*TasksLocators.column_by_status_id(status_id))

        actions = ActionChains(self.driver)
        actions.move_to_element(card).click_and_hold().pause(0.3)
        actions.move_to_element(column).pause(0.3)
        actions.release().perform()

    def open_edit(self, title):
        card = self.driver.find_element(*TasksLocators.card_by_title(title))
        card.find_element(*TasksLocators.EDIT_BUTTON).click()

    def delete_task(self, title):
        card = self.driver.find_element(*TasksLocators.card_by_title(title))
        card.find_element(*TasksLocators.EDIT_BUTTON).click()
        self.wait.until(
            EC.element_to_be_clickable(TasksLocators.DELETE_BUTTON)
        ).click()

    def filter_by_status(self, text):
        self.driver.find_element(*TasksLocators.FILTER_STATUS).click()
        self.wait.until(
            EC.element_to_be_clickable(TasksLocators.option_by_text(text))
        ).click()

    def filter_by_assignee(self, text):
        self.driver.find_element(*TasksLocators.FILTER_ASSIGNEE).click()
        self.wait.until(
            EC.element_to_be_clickable(TasksLocators.option_by_text(text))
        ).click()

    def filter_by_label(self, text):
        self.driver.find_element(*TasksLocators.FILTER_LABEL).click()
        self.wait.until(
            EC.element_to_be_clickable(TasksLocators.option_by_text(text))
        ).click()

    def count_tasks(self):
        return len(self.driver.find_elements(*TasksLocators.TASKS))

    def is_title_visible(self):
        return self.driver.find_element(*TasksLocators.TITLE_INPUT).is_displayed()

    def is_status_visible(self):
        return self.driver.find_element(*TasksLocators.STATUS_SELECT).is_displayed()

    def is_assignee_visible(self):
        return self.driver.find_element(*TasksLocators.ASSIGNEE_SELECT).is_displayed()

    def wait_for_board(self):
        self.wait.until(
            EC.presence_of_element_located(TasksLocators.TASKS)
        )

    def read_title(self):
        return self.driver.find_element(
            *TasksLocators.TITLE_INPUT
        ).get_attribute("value")

    def read_status(self):
        return self.driver.find_element(
            *TasksLocators.STATUS_SELECT
        ).text.strip()

    def fill_title_for_edit(self, title):
        field = self.driver.find_element(*TasksLocators.TITLE_INPUT)
        field.click()
        current = field.get_attribute("value")
        for _ in current:
            field.send_keys(Keys.BACKSPACE)
        field.send_keys(title)

    def get_snackbar_text(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, ".MuiSnackbarContent-message")
            )
        ).text

    def tab (self):
        self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.TAB)

    def select_status_for_edit(self, text):
        self.wait.until(
            EC.element_to_be_clickable(TasksLocators.STATUS_SELECT)
        ).click()

        option = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, f"//li[contains(normalize-space(), '{text}')]")
            )
        )
        option.click()

        self.wait.until(
            lambda d: d.find_element(
                *TasksLocators.STATUS_SELECT
            ).text.strip() == text
        )