from selenium.webdriver.common.by import By


class LabelsLocators:
    CREATE_BUTTON = (By.CSS_SELECTOR, 'a[href="#/labels/create"]')
    NAME_INPUT = (By.NAME, 'name')
    SAVE_BUTTON = (By.CSS_SELECTOR, 'button[aria-label="Save"]')
    NAME_TO_SORT = (By.CSS_SELECTOR, 'span[aria-label="Sort by name ascending"]')
    ID_TO_SORT = (By.CSS_SELECTOR, 'span[aria-label="Sort by id ascending"]')
    ROW = (By.CSS_SELECTOR, 'tr.RaDatagrid-clickableRow')
    SELECT_ROW = (By.CSS_SELECTOR, 'input[type="checkbox"]')
    SELECT_ALL = (By.CSS_SELECTOR, 'input[aria-label="Select all"]')
    DELETE_BUTTON = (By.CSS_SELECTOR, 'button[aria-label="Delete"]')
    BODY = (By.TAG_NAME, 'body')
    NAME_CELL = 'td.column-name'
    ID_CELL = 'td.column-id'
    CREATED_AT_CELL = 'td.column-createdAt'
    EMPTY_PAGE = (By.CSS_SELECTOR, '.RaEmpty-message')
    SNACKBAR = (By.CSS_SELECTOR, '.MuiSnackbarContent-message')


    @staticmethod
    def row_by_name(name):
        return (
            By.XPATH,
            f"//tr[.//td[contains(@class,'column-name') "
            f"and normalize-space()='{name}']]",
        )
