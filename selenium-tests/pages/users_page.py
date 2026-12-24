from pages.actions.users_actions import UsersActions

class UsersPage:
    def __init__(self, driver, base_url):
        self.actions = UsersActions(driver, base_url)

    def open(self):
        self.driver.get(self.base_url + "#/users")

    def create_new_user(self):
        self.actions.open_create_user()

    def delete(self):
        self.actions.delete()

    def fill_new_user(self, email, firstname, lastname):
        self.actions.fill_user(email, firstname, lastname)

    def fill_email(self, email):
        self.actions.fill_email(email)

    def save_user(self):
        self.actions.save_new_user()

    def select_all_users(self):
        self.actions.select_all_users()

    def select_user_by_email(self, email):
        self.actions.select_user(email)

    def get_user_data(self, email):
        return self.actions.get_user_data(email)

    def open_edit(self, email):
        self.actions.open_edit(email)

    def row_count(self):
        return self.actions.row_count()

    def is_user_present(self, email):
        return self.actions.is_user_present(email)

    def clear_email(self):
        self.actions.clear_email()

    def wait_for_list(self):
        self.actions.wait_for_list_loaded()

    def read_email(self):
        return self.actions.read_email()

    def read_firstname(self):
        return self.actions.read_firstname()

    def read_lastname(self):
        return self.actions.read_lastname()

    def snackbar(self):
        return self.actions.get_snackbar_text()

    def go_to_users(self):
        self.actions.go_to_users()

    def is_empty(self):
        return self.actions.is_empty()

    def fill_email_for_edit(self, email):
        self.actions.fill_email_for_edit(email)



