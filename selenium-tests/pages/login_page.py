from pages.actions.login_actions import LoginActions

class LoginPage:
    def __init__(self, driver, base_url):
        self.actions = LoginActions(driver, base_url)

    def open(self):
        self.actions.open()

    def login(self, username, password):
        self.actions.login(username, password)