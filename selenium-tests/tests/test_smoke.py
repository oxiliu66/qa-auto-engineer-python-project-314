import pytest
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.locators.login_locators import LoginLocators
import logging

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
    assert "/login" in driver.current_url

