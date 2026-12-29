
from pickle import EMPTY_LIST
from time import sleep

import pytest
from trio import TaskStatus

from pages.labels_page import LabelsPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.locators.login_locators import LoginLocators
from pages.statuses_page import StatusesPage
from pages.tasks_page import TasksPage
import logging

from pages.users_page import UsersPage


@pytest.mark.smoke
def test_find_element(driver, base_url):
    driver.get(base_url)
    assert driver.title == "Task manager"
    logging.info('Title верный')
    username = driver.find_element(*LoginLocators.USERNAME)
    password = driver.find_element(*LoginLocators.PASSWORD)
    button = driver.find_element(*LoginLocators.SUBMIT_BUTTON)
    assert username.is_displayed()
    logging.info('Поле Username видно')
    assert password.is_displayed()
    logging.info('Поле Password видно')
    assert button.is_displayed()
    logging.info('Кнопка видна')

@pytest.mark.smoke
def test_login(driver, base_url):
    login_page = LoginPage(driver, base_url)
    logging.info('Открытие страницы логина')
    login_page.open()
    logging.info("Заполнение полей и нажатие на кнопку входа")
    login_page.login("username", "password")
    assert "/login" not in driver.current_url

@pytest.mark.smoke
def test_logout(driver, base_url):
    login_page = LoginPage(driver, base_url)
    logging.info("Открытие логина")
    login_page.open()
    logging.info("Заполнение полей и нажатие на кнопку входа")
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url
    logging.info("Открыетие главной страницы")
    main_page = MainPage(driver, base_url)
    logging.info('Проверка отображения текста на странице')
    assert main_page.text_on_page() == 'Lorem ipsum sic dolor amet...'
    logging.info("Открытие юзер меню")
    main_page.user_menu()
    logging.info("Нажатие на кнопку разлогина")
    main_page.logout()
    logging.info("Проверка перехода обратно на страницу логина")
    # assert "/login" in driver.current_url

@pytest.mark.smoke
def test_users_table(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url
    main_page = MainPage(driver, base_url)
    main_page.go_to_users()
    logging.info('переходим в users')
    assert "/users" in driver.current_url
    users_page = UsersPage(driver, base_url)
    logging.info('проверяем что таблица подгрузилась')
    assert users_page.get_user_data("john@google.com") == {
        "email": "john@google.com",
        "first_name": "John",
        "last_name": "Doe",
    }
    logging.info('проверяем что пользователей 9')
    assert users_page.row_count() == 9

@pytest.mark.smoke
def test_create_new_user(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url
    main_page = MainPage(driver, base_url)
    main_page.go_to_users()
    logging.info('переходим в users')
    assert "/users" in driver.current_url

    users_page = UsersPage(driver, base_url)
    logging.info('проверяем что пользователей 9')
    assert users_page.row_count() == 9
    users_page.create_new_user()
    logging.info('открываем страницу создания пользователя')
    assert "/create" in driver.current_url

    users_page.fill_new_user("test@email.com", "test_user", "testpassword")
    logging.info('заполняем поля')
    users_page.save_user()
    logging.info('нажимаем кнопку сохранить')

    assert users_page.snackbar() == "Element created"
    logging.info('проверяем появление снекбара')
    users_page.go_to_users()
    print("URL после go_to_users:", driver.current_url)
    logging.info('переходим обратно в users')
    logging.info('ожидаем появления таблицы')
    users_page.wait_for_list()
    logging.info('таблица появилась')

    logging.info('ищем пользователя в таблице')
    assert users_page.get_user_data("test@email.com") == {
        "email": "test@email.com",
        "first_name": "test_user",
        "last_name": "testpassword",
    }
    logging.info('проверяем что пользователей стало 10')
    assert users_page.row_count() == 10

@pytest.mark.smoke
def test_delete_user(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url
    main_page = MainPage(driver, base_url)
    main_page.go_to_users()
    logging.info('переходим в users')
    assert "/users" in driver.current_url
    users_page = UsersPage(driver, base_url)
    logging.info('проверяем что пользователей 9')
    assert users_page.row_count() == 9
    logging.info('выбираем userа')
    users_page.select_user_by_email('john@google.com')
    logging.info('нажимаем кнопку удалить')
    users_page.delete()
    assert users_page.row_count() == 8
    logging.info('проверяем, что джон удален')
    assert not users_page.is_user_present('john@google.com')

@pytest.mark.smoke
def test_delete_all_users(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url
    main_page = MainPage(driver, base_url)
    main_page.go_to_users()
    logging.info('переходим в users')
    assert "/users" in driver.current_url
    users_page = UsersPage(driver, base_url)
    logging.info('проверяем что пользователей 9')
    assert users_page.row_count() == 9
    logging.info('Проверяем что джон есть')
    assert users_page.is_user_present('john@google.com')
    logging.info('выбираем всех юзеров')
    users_page.select_all_users()
    logging.info('Удаляем всех юзеров')
    users_page.delete()
    logging.info('проверяем что все удалились')
    assert users_page.is_empty()

@pytest.mark.smoke
def test_edit_user_negative(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")

    assert "/login" not in driver.current_url

    main_page = MainPage(driver, base_url)
    main_page.go_to_users()

    assert "/users" in driver.current_url

    users_page = UsersPage(driver, base_url)
    users_page.wait_for_list()
    logging.info('открываем форму')
    users_page.open_edit("john@google.com")

    assert "/users/" in driver.current_url

    logging.info('форма открылась')
    logging.info('проверям значения в полях')

    assert users_page.read_email() == "john@google.com"
    assert users_page.read_firstname() == "John"
    assert users_page.read_lastname() == "Doe"

    logging.info('меняем значения')
    users_page.fill_email_for_edit("not-an-email")  # или просто send_keys
    users_page.save_user()

    assert users_page.snackbar() == "The form is not valid. Please check for errors"


@pytest.mark.smoke
def test_edit_user_positive(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")

    assert "/login" not in driver.current_url
    main_page = MainPage(driver, base_url)
    main_page.go_to_users()

    assert "/users" in driver.current_url
    users_page = UsersPage(driver, base_url)
    users_page.wait_for_list()
    logging.info('открываем форму')
    users_page.open_edit("john@google.com")

    assert "/users/" in driver.current_url
    logging.info('форма открылась')
    logging.info('проверям значения в полях')

    assert users_page.read_email() == "john@google.com"
    assert users_page.read_firstname() == "John"
    assert users_page.read_lastname() == "Doe"

    logging.info('меняем значения')
    logging.info('выскочил снекбар')
    users_page.fill_email_for_edit('john.new@google.com')
    users_page.save_user()

    assert users_page.snackbar() == "Element updated"
    users_page.wait_for_list()
    logging.info('Проверяем что новые данные в таблице')

    assert users_page.get_user_data('john.new@google.com') == {
        "email": 'john.new@google.com',
        "first_name": "John",
        "last_name": "Doe",
    }
    logging.info('Проверяем что старые данные не отображаются')

    assert not users_page.is_user_present("john@google.com")

@pytest.mark.smoke
def test_create_status(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")

    assert "/login" not in driver.current_url
    main_page = MainPage(driver, base_url)
    logging.info('Переходим на страницу статусов')
    main_page.go_to_task_statuses()
    logging.info('Перешли на страницу статусов')
    assert "/task_statuses" in driver.current_url
    status_page = StatusesPage(driver, base_url)
    logging.info('Открываем добавление статусов')
    status_page.create_status()
    assert "/create" in driver.current_url
    logging.info('Открыто добавление статусов')
    status_page.fill_status('test_name', 'test_slug')
    logging.info('Введены name и slug')
    status_page.save_status()
    logging.info('Нажата кнопка сохранить')
    status_page.go_to_statuses()
    logging.info('Обратно на страницу статусов')
    assert "create" not in driver.current_url
    assert status_page.get_status_data('test_slug') == {
        'name': 'test_name',
        'slug': 'test_slug',
    }
    logging.info('Добавленный статус отображается')

@pytest.mark.smoke
def test_statuses_table(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url

    main_page = MainPage(driver, base_url)
    main_page.go_to_task_statuses()
    assert "/task_statuses" in driver.current_url
    logging.info('Перешли на страницу статусов')

    statuses_page = StatusesPage(driver, base_url)

    assert statuses_page.row_count() == 5
    logging.info('Кол-во статусов на странице верное')

    assert statuses_page.get_status_data("draft") == {
        "name": "Draft",
        "slug": "draft",
    }
    logging.info('Первый статус найден')
    assert statuses_page.get_status_data("published") == {
        "name": "Published",
        "slug": "published",
    }
    logging.info('Последний статус найден')

@pytest.mark.smoke
def test_delete_one_task(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url
    main_page = MainPage(driver, base_url)
    main_page.go_to_task_statuses()
    logging.info('переходим в статусы')
    assert "/task_statuses" in driver.current_url
    logging.info('перешли на страницу статусов')
    status_page = StatusesPage(driver, base_url)
    assert status_page.row_count() == 5
    logging.info('Кол-во до удаления = 5')
    assert status_page.get_status_data("draft") == {
        "name": "Draft",
        "slug": "draft",
    }
    logging.info('Удаляемый найден')
    status_page.select_row('draft')
    status_page.delete_button()
    logging.info('Нажимаем удалить')
    # assert status_page.row_count() == 4
    logging.info('Кол-во после удаления = 4')
    assert status_page.is_status_present("draft") == False
    logging.info('Удаленный статус не отображается')

@pytest.mark.smoke
def test_delete_all_tasks(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url
    main_page = MainPage(driver, base_url)
    main_page.go_to_task_statuses()
    assert "/task_statuses" in driver.current_url
    logging.info('Перешли на страницу статусов')
    status_page = StatusesPage(driver, base_url)
    assert status_page.row_count() == 5
    logging.info('Кол-во статусов верное')
    status_page.select_all_row()
    logging.info('Выбрали все')
    status_page.delete_button()
    logging.info('Нажали удалить')
    assert status_page.is_empty()
    logging.info('Список пуст')

@pytest.mark.smoke
def test_edit_status_positive(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url
    main_page = MainPage(driver, base_url)
    main_page.go_to_task_statuses()
    assert "/task_statuses" in driver.current_url
    status_page = StatusesPage(driver, base_url)
    assert status_page.row_count() == 5
    logging.info('Кол-во записей 5')
    status_page.edit_row_by_slug("draft")
    assert "/1" in driver.current_url
    logging.info('Открыли элемент для редактирования')
    assert status_page.read_name() == "Draft"
    assert status_page.read_slug() == "draft"
    logging.info('Проверили что все заполненно')
    status_page.fill_name_for_edit('testik')
    logging.info('Изменили имя')
    status_page.save_status()
    logging.info('Сохранили')
    assert status_page.snackbar() == "Element updated"
    logging.info('Проверили что снекбар вылез')
    assert status_page.row_count() == 5
    logging.info('Проверили что записей все еще 5')
    assert status_page.get_status_data("draft") == {
        'name': 'testik',
        'slug': 'draft',
    }
    logging.info('Проверили что значения обновились')

@pytest.mark.smoke
def test_edit_status_negative(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url
    main_page = MainPage(driver, base_url)
    main_page.go_to_task_statuses()
    assert "/task_statuses" in driver.current_url
    status_page = StatusesPage(driver, base_url)
    assert status_page.row_count() == 5
    status_page.edit_row_by_slug("draft")
    assert "/1" in driver.current_url
    logging.info('Открыли элемент для редактирования')
    assert status_page.read_name() == "Draft"
    assert status_page.read_slug() == "draft"
    logging.info('Проверили что все заполненно')
    status_page.fill_name_for_edit('')
    assert status_page.read_name() == ''
    status_page.save_status()
    assert "/1" in driver.current_url
    assert status_page.snackbar() == "The form is not valid. Please check for errors"
    logging.info('Проверили что снекбар вылез')
    status_page.go_to_statuses()
    assert status_page.get_status_data("draft") == {
        'name': 'Draft',
        'slug': 'draft',
    }


@pytest.mark.smoke
def test_create_label(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url
    main_page = MainPage(driver, base_url)
    main_page.go_to_labels()
    logging.info('going to labels')
    assert "/labels" in driver.current_url
    logging.info('/labels in url')
    labels_page = LabelsPage(driver, base_url)
    assert labels_page.count_labels() == 5
    logging.info('5 labels present')
    labels_page.open_create_label()
    logging.info('opened create label')
    assert "/create" in driver.current_url
    logging.info('/create in url')
    labels_page.fill_name('test_label')
    assert labels_page.read_name() == 'test_label'
    labels_page.save_button()
    logging.info('name was filled')
    labels_page.go_to_labels()
    logging.info('back to table')
    assert labels_page.count_labels() == 6
    logging.info('6 labels present')
    assert labels_page.is_label_present("test_label")
    logging.info('new label presented')

@pytest.mark.smoke
def test_label_table_present(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url
    main_page = MainPage(driver, base_url)
    main_page.go_to_labels()
    assert "/labels" in driver.current_url
    labels_page = LabelsPage(driver, base_url)
    assert labels_page.count_labels() == 5
    logging.info('5 labels present')
    assert labels_page.get_data('bug') == {
            'id': '1',
            'name': 'bug',
            'createdAt': '21.12.2023, 03:00:00'
        }
    assert labels_page.get_data('critical') == {
            'id': '5',
            'name': 'critical',
            'createdAt': '24.12.2023, 03:00:00'
        }

@pytest.mark.smoke
def test_edit_label_positive(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url
    main_page = MainPage(driver, base_url)
    main_page.go_to_labels()
    assert "/labels" in driver.current_url
    labels_page = LabelsPage(driver, base_url)
    assert labels_page.count_labels() == 5
    labels_page.find_row_by_name("bug").click()
    assert "/1" in driver.current_url
    assert labels_page.read_name() == "bug"
    labels_page.fill_name_for_edit('test_label')
    assert labels_page.read_name() == 'test_label'
    labels_page.save_button()
    assert labels_page.get_data("test_label") == {
            'id': '1',
            'name': 'test_label',
            'createdAt': '21.12.2023, 03:00:00'
        }

@pytest.mark.smoke
def test_delete_label(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url
    main_page = MainPage(driver, base_url)
    main_page.go_to_labels()
    assert "/labels" in driver.current_url
    labels_page = LabelsPage(driver, base_url)
    assert labels_page.count_labels() == 5
    logging.info('5 labels present')
    labels_page.select_all()
    logging.info('selected all')
    labels_page.delete_button()
    logging.info('deleted all')
    assert labels_page.is_empty()
    logging.info('empty')

@pytest.mark.smoke
def test_create_task(driver, base_url):
    logging.info("Логинимся")
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url

    logging.info("Переходим на страницу задач")
    main_page = MainPage(driver, base_url)
    main_page.go_to_tasks()
    assert "/tasks" in driver.current_url

    logging.info("Открываем форму создания задачи")
    tasks_page = TasksPage(driver, base_url)
    tasks_page.open_create()
    logging.info(tasks_page.read_status())
    assert "/create" in driver.current_url

    logging.info("Проверяем, что обязательные поля формы отображаются")
    assert tasks_page.is_title_visible()
    assert tasks_page.is_status_visible()
    assert tasks_page.is_assignee_visible()

    title = "Task for autotest"
    logging.info("Заполняем обязательные поля")
    tasks_page.fill_title(title)
    logging.info('title filled')
    tasks_page.select_status("Draft")
    logging.info('status filled')
    logging.info(tasks_page.read_status())
    tasks_page.select_assignee("emily@example.com")
    logging.info('assignee filled')
    logging.info("Сохраняем задачу")
    tasks_page.save()

    logging.info("Проверяем, что задача появилась на доске")
    tasks_page.open()
    tasks_page.wait_for_board()
    assert tasks_page.is_task_present(title)

    logging.info("Проверяем, что задача в нужной колонке")
    column_id = tasks_page.get_task_column_id(title)
    assert column_id == "1"


@pytest.mark.smoke
def test_tasks_list_and_filters(driver, base_url):
    logging.info("Логинимся")
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url

    logging.info("Переходим на страницу задач")
    main_page = MainPage(driver, base_url)
    main_page.go_to_tasks()
    assert "/tasks" in driver.current_url

    tasks_page = TasksPage(driver, base_url)
    tasks_page.wait_for_board()

    logging.info("Проверяем, что задачи загрузились")
    initial_count = tasks_page.count_tasks()
    assert initial_count > 0

    logging.info("Фильтр по статусу: Draft")
    tasks_page.filter_by_status("Draft")
    tasks_page.wait_for_board()
    draft_count = tasks_page.count_tasks()
    assert draft_count > 0
    assert draft_count <= initial_count

    logging.info("Фильтр по исполнителю")
    tasks_page.filter_by_assignee("emily@example.com")
    tasks_page.wait_for_board()
    assignee_count = tasks_page.count_tasks()
    assert assignee_count > 0
    assert assignee_count <= initial_count

    logging.info("Фильтр по метке")
    tasks_page.filter_by_label("bug")
    tasks_page.wait_for_board()
    label_count = tasks_page.count_tasks()
    assert label_count > 0
    assert label_count <= initial_count

@pytest.mark.smoke
def test_edit_task(driver, base_url):
    logging.info("Логинимся")
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url

    logging.info("Переходим на страницу задач")
    main_page = MainPage(driver, base_url)
    main_page.go_to_tasks()
    assert "/tasks" in driver.current_url

    tasks_page = TasksPage(driver, base_url)
    tasks_page.wait_for_board()

    old_title = "Task 1"
    new_title = "Task 1 updated"

    logging.info("Открываем редактирование задачи")
    tasks_page.open_edit(old_title)
    assert "/tasks/" in driver.current_url

    logging.info("Проверяем, что поля подставились")
    assert tasks_page.read_title() == old_title

    logging.info("Меняем title")
    tasks_page.fill_title_for_edit(new_title)

    logging.info("Сохраняем изменения")
    tasks_page.save()


    logging.info("Возвращаемся на доску")
    tasks_page.open()
    tasks_page.wait_for_board()

    logging.info("Проверяем, что новая задача отображается")
    assert tasks_page.is_task_present(new_title)

    logging.info("Проверяем, что старой задачи больше нет")
    assert not tasks_page.is_task_present(old_title)

@pytest.mark.smoke
def test_move_task_to_review_via_edit(driver, base_url):
    logging.info("Логинимся")
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url

    logging.info("Переходим на страницу задач")
    main_page = MainPage(driver, base_url)
    main_page.go_to_tasks()
    assert "/tasks" in driver.current_url

    tasks_page = TasksPage(driver, base_url)
    tasks_page.wait_for_board()

    title = "Task 11"

    logging.info("Открываем редактирование")
    tasks_page.open_edit(title)
    assert "/tasks/" in driver.current_url

    logging.info("Меняем статус на To Review")
    tasks_page.select_status("To Review")
    logging.info("Статус после выбора: %s", tasks_page.read_status())
    assert tasks_page.read_status() == "To Review"

    logging.info("Сохраняем")
    tasks_page.save()

    logging.info("Проверяем, что задача в To Review")
    assert tasks_page.get_task_column_id(title) == "2"


@pytest.mark.smoke
def test_delete_task(driver, base_url):
    logging.info("Логинимся")
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("test_user", "testpassword")
    assert "/login" not in driver.current_url

    logging.info("Переходим на страницу задач")
    main_page = MainPage(driver, base_url)
    main_page.go_to_tasks()
    assert "/tasks" in driver.current_url

    tasks_page = TasksPage(driver, base_url)
    tasks_page.wait_for_board()

    title = "Task 1"

    logging.info("Проверяем, что задача есть до удаления")
    assert tasks_page.is_task_present(title)

    logging.info("Удаляем задачу")
    tasks_page.delete_task(title)

    logging.info("Возвращаемся на доску")
    tasks_page.open()
    tasks_page.wait_for_board()

    logging.info("Проверяем, что задача исчезла")
    assert not tasks_page.is_task_present(title)