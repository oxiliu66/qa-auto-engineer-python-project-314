from pages.actions.main_page_actions import MainPageActions

class MainPage:
    def __init__(self, driver, base_url):
        self.actions = MainPageActions(driver, base_url)

    def open(self):
        self.actions.open()

    def user_menu(self):
        self.actions.user_menu()

    def switch_theme(self):
        self.actions.switch_theme()

    def open_burger(self):
        self.actions.open_burger()

    def close_burger(self):
        self.actions.close_burger()

    def go_to_dashboard(self):
        self.actions.go_to_dashboard()

    def go_to_tasks(self):
        self.actions.go_to_tasks()

    def go_to_labels(self):
        self.actions.go_to_labels()

    def go_to_users(self):
        self.actions.go_to_users()

    def go_to_task_statuses(self):
        self.actions.go_to_task_statuses()

    def logout(self):
        self.actions.click_logout()

    def text_on_page(self):
        return self.actions.find_text()
