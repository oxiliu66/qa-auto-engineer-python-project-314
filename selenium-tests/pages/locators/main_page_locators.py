from selenium.webdriver.common.by import By

class MainPageLocators:
    USER_MENU = (By.CSS_SELECTOR, 'button.RaUserMenu-userButton')
    MODE_SWITCHER = (By.CSS_SELECTOR, 'button[aria-label="Toggle light/dark mode"]')
    DASHBOARD = (By.CSS_SELECTOR, 'a[href="#/"]')
    TASK = (By.CSS_SELECTOR, 'a[href="#/tasks"]')
    USERS = (By.CSS_SELECTOR, 'a[href="#/users"]')
    LABELS = (By.CSS_SELECTOR, 'a[href="#/labels"]')
    TASK_STATUSES = (By.CSS_SELECTOR, 'a[href="#/task_statuses"]')
    CLOSE_BURGER = (By.CSS_SELECTOR, 'button[aria-label="Close menu"]')
    OPEN_BURGER = (By.CSS_SELECTOR, 'button[aria-label="Open menu"]')
    LOGOUT = (By.CSS_SELECTOR, 'li[role="menuitem"].logout')
    TEXT_ON_PAGE = (By.CSS_SELECTOR, '.MuiCardContent-root.css-15q2cw4')
    SAVE_BUTTON = (By.CSS_SELECTOR, 'button[aria-label="Save"]')





