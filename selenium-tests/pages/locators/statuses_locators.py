from selenium.webdriver.common.by import By

class StatusLocators:
    CREATE_BUTTON = (By.CSS_SELECTOR, 'a[href="#/task_statuses/create"]')
    NAME_INPUT = (By.NAME, 'name')
    SLUG_INPUT = (By.NAME, 'slug')
    SAVE_BUTTON = (By.CSS_SELECTOR, 'button[aria-label="Save"]')
    NAME_TO_SORT = (By.CSS_SELECTOR, 'span[aria-label="Sort by name ascending"]')
    SLUG_TO_SORT = (By.CSS_SELECTOR, 'span[aria-label="Sort by slug ascending"]')
    ROW = (By.CSS_SELECTOR, 'tr.RaDatagrid-clickableRow')
    SELECT_ROW = (By.CSS_SELECTOR, 'input[type="checkbox"]')
    SELECT_ALL = (By.CSS_SELECTOR, 'input[aria-label="Select all"]')
    DELETE_BUTTON = (By.CSS_SELECTOR, 'button[aria-label="Delete"]')
    BODY = (By.TAG_NAME, 'body')
    NAME_CELL = 'td.column-name'
    SLUG_CELL = 'td.column-slug'
    EMPTY_PAGE = (By.CSS_SELECTOR, '.RaEmpty-message')
    SNACKBAR = (By.CSS_SELECTOR, '.MuiSnackbarContent-message')


    @staticmethod
    def row_by_slug(slug):
        return (
            By.XPATH,
            f"//tr[.//td[contains(@class,'column-slug') "
            f"and normalize-space()='{slug}']]",
        )