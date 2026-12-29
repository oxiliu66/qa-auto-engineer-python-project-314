from pages.actions.tasks_actions import TasksActions


class TasksPage:
    def __init__(self, driver, base_url):
        self.actions = TasksActions(driver, base_url)

    # --- открытие ---
    def open(self):
        self.actions.open_tasks()

    def open_create(self):
        self.actions.open_create()

    def open_edit(self, title):
        self.actions.open_edit(title)

    # --- форма create/edit ---
    def fill_title(self, title):
        self.actions.fill_title(title)

    def fill_content(self, content):
        self.actions.fill_content(content)

    def select_status(self, text):
        self.actions.select_status(text)

    def select_assignee(self, text):
        self.actions.select_assignee(text)

    def select_label(self, text):
        self.actions.select_label(text)

    def save(self):
        self.actions.save()

    # --- список / доска ---
    def is_task_present(self, title):
        return self.actions.is_task_present(title)

    def get_task_column_id(self, title):
        return self.actions.get_task_column_id(title)

    def move_task_to_column(self, title, status_id):
        self.actions.move_task_to_column(title, status_id)

    def delete_task(self, title):
        self.actions.delete_task(title)

    def filter_by_status(self, text):
        self.actions.filter_by_status(text)

    def filter_by_assignee(self, text):
        self.actions.filter_by_assignee(text)

    def filter_by_label(self, text):
        self.actions.filter_by_label(text)

    def count_tasks(self):
        return self.actions.count_tasks()

    def is_title_visible(self):
        return self.actions.is_title_visible()

    def is_status_visible(self):
        return self.actions.is_status_visible()

    def is_assignee_visible(self):
        return self.actions.is_assignee_visible()

    def wait_for_board(self):
        self.actions.wait_for_board()

    def read_title(self):
        return self.actions.read_title()

    def fill_title_for_edit(self, title):
        self.actions.fill_title_for_edit(title)

    def get_snackbar_text(self):
        return self.actions.get_snackbar_text()

    def tab(self):
        self.actions.tab()

    def read_status(self):
        return self.actions.read_status()

    def select_status_for_edit(self, text):
        self.actions.select_status_for_edit(text)


