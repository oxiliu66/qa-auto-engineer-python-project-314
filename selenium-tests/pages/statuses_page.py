from pages.actions.statuses_actions import StatusesActions

class StatusesPage:
    def __init__(self, driver, base_url):
        self.actions = StatusesActions(driver, base_url)

    def open(self):
        self.actions.open()

    def create_status(self):
        self.actions.open_create_statuses()

    def fill_status(self, name, slug):
        self.actions.fill_status(name, slug)

    def fill_name(self, name):
        self.actions.fill_name(name)

    def save_status(self):
        self.actions.save_button()

    def find_row(self, slug):
        return self.actions.find_row_by_slug(slug)

    def select_row(self, slug):
        self.actions.select_row_by_slug(slug)

    def select_all_row(self):
        self.actions.select_all()

    def delete_row(self, slug):
        self.actions.delete_row(slug)

    def row_count(self):
        return self.actions.count_row()

    def go_to_statuses(self):
        self.actions.go_to_statuses()

    def get_status_data(self, slug):
        return self.actions.get_status_data(slug)

    def delete_button(self):
        self.actions.delete_button()

    def is_status_present(self, slug):
        return self.actions.is_status_present(slug)

    def is_empty(self):
        return self.actions.is_empty()

    def read_name(self):
        return self.actions.read_name()

    def read_slug(self):
        return self.actions.read_slug()

    def snackbar(self):
        return self.actions.get_snackbar_text()

    def edit_row_by_slug(self, slug):
        self.actions.open_edit_row_by_slug(slug)

    def fill_name_for_edit(self, name):
        self.actions.fill_name_for_edit(name)


