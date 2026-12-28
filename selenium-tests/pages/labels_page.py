from pages.actions.labels_actions import LabelsActions

class LabelsPage:
    def __init__(self, driver, base_url):
        self.actions = LabelsActions(driver, base_url)

    def open(self):
        self.actions.open()

    def open_create_label(self):
        self.actions.open_create_labels()

    def fill_name(self, name):
        self.actions.fill_name(name)

    def save_button(self):
        self.actions.save_button()

    def find_row_by_name(self, name):
        return self.actions.find_row_by_name(name)

    def select_row_by_name(self, name):
        self.actions.select_row_by_name(name)

    def delete_button(self):
        self.actions.delete_button()

    def select_all(self):
        self.actions.select_all()

    def get_data(self, name):
        return self.actions.get_status_data(name)

    def is_label_present(self, name):
        return self.actions.is_label_present(name)

    def read_name(self):
        return self.actions.read_name()

    def snackbar(self):
        return self.actions.get_snackbar_text()

    def go_to_labels(self):
        self.actions.go_to_labels()

    def count_labels(self):
        return self.actions.count_row()

    def go_to_create_labels(self):
        self.actions.go_to_create_labels()

    def fill_name_for_edit(self, name):
        self.actions.fill_name_for_edit(name)

    def is_empty(self):
        return self.actions.is_empty()
