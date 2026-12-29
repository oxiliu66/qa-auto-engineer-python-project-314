from selenium.webdriver.common.by import By


class TasksLocators:
    TASKS_MENU_ITEM = (By.CSS_SELECTOR, "a[href='#/tasks']")

    CREATE_BUTTON = (By.CSS_SELECTOR, "a[href='#/tasks/create']")
    SAVE_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    TITLE_INPUT = (By.CSS_SELECTOR, "input[name='title']")
    CONTENT_INPUT = (By.CSS_SELECTOR, "textarea[name='content']")

    STATUS_SELECT = (
    By.CSS_SELECTOR,
    ".ra-input-status_id .MuiSelect-select",
)
    ASSIGNEE_SELECT = (
        By.CSS_SELECTOR,
        ".ra-input-assignee_id .MuiSelect-select",
    )
    LABEL_SELECT = (
        By.CSS_SELECTOR,
        "[data-testid='selectArray'] .MuiSelect-select",
    )



    # фильтры на странице списка
    FILTER_STATUS = (
        By.CSS_SELECTOR,
        "[data-source='status_id'] .MuiSelect-select",
    )
    FILTER_ASSIGNEE = (
        By.CSS_SELECTOR,
        "[data-source='assignee_id'] .MuiSelect-select",
    )
    FILTER_LABEL = (
        By.CSS_SELECTOR,
        "[data-source='label_id'] .MuiSelect-select",
    )

    TASKS = (By.CSS_SELECTOR, ".MuiCard-root")

    EDIT_BUTTON = (By.CSS_SELECTOR, "a[aria-label='Edit']")
    DELETE_BUTTON = (By.CSS_SELECTOR, "button[aria-label='Delete']")

    @staticmethod
    def card_by_title(title):
        return (
            By.XPATH,
            f"//div[@data-rfd-draggable-id]"
            f"[.//div[contains(@class,'MuiTypography-h5') and normalize-space()='{title}']]",
        )

    @staticmethod
    def column_by_status_id(status_id):
        return (By.CSS_SELECTOR, f"div[data-rfd-droppable-id='{status_id}']")

    @staticmethod
    def option_by_text(text):
        return (
            By.XPATH,
            f"//li[@role='option' and normalize-space()='{text}']",
        )