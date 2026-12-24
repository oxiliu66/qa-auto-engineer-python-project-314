from selenium.webdriver.common.by import By

class UsersLocators:
    CREATE_BUTTON = (By.CSS_SELECTOR, 'a[aria-label="Create"]')
    EMAIL_SORT = (By.CSS_SELECTOR, 'button[aria-label="Sort by email ascending"]')
    NAME_SORT = (By.CSS_SELECTOR, 'button[aria-label="Sort by first name ascending"]')
    LASTNAME_SORT = (By.CSS_SELECTOR, 'button[aria-label="Sort by last name ascending"]')
    DELETE_BUTTON = (By.CSS_SELECTOR, 'button[aria-label="Delete"]')
    SAVE_BUTTON = (By.CSS_SELECTOR, 'button[type="submit"][aria-label="Save"]')
    EMAIL_INPUT = (By.CSS_SELECTOR, 'input[name="email"]')
    FIRSTNAME_INPUT = (By.CSS_SELECTOR, 'input[name="firstName"]')
    LASTNAME_INPUT = (By.CSS_SELECTOR, 'input[name="lastName"]')
    TABLE = (By.CSS_SELECTOR, 'table.RaDatagrid-table')
    ROWS = (By.CSS_SELECTOR, 'tr.RaDatagrid-row')
    EMAIL_CELL = 'td.column-email'
    FIRST_NAME_CELL = 'td.column-firstName'
    LAST_NAME_CELL = 'td.column-lastName'
    ID_CELL = 'td.column-id'
    SELECT_ALL = (By.CSS_SELECTOR, 'input[aria-label="Select all"]')
    SELECT_ONE = (By.CSS_SELECTOR, 'input[type="checkbox"]')
    BODY = (By.TAG_NAME, 'body')
    SNACKBAR = (By.CSS_SELECTOR, '.MuiSnackbarContent-message')
    SNACKBARS = (By.CSS_SELECTOR, '.MuiSnackbarContent-message')
    EMPTY_PAGE = (By.CSS_SELECTOR, '.RaEmpty-message')

    @staticmethod
    def row_by_email(email):
        return (
            By.XPATH,
            f"//tr[.//td[contains(@class,'column-email') "
            f"and normalize-space()='{email}']]",
        )