from time import sleep

import pytest
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.locators.login_locators import LoginLocators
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

