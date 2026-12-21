import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.smoke
def test_switch_to_next_page(driver, base_url):
    driver.get(base_url)

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[name="username"]'))
    )
    assert driver.title == "Task manager"

    username = driver.find_element(By.CSS_SELECTOR, 'input[name="username"]')
    username.send_keys("Test_username")
    driver.find_element(By.TAG_NAME, 'body').click()

    password = driver.find_element(By.CSS_SELECTOR, 'input[name="password"]')
    password.send_keys("testpassword")
    driver.find_element(By.TAG_NAME, 'body').click()
    button = driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
    button.click()

    assert '#/' in driver.current_url

@pytest.mark.smoke
def test_find_element(driver, base_url):
    driver.get(base_url)
    assert driver.title == "Task manager"
    username = driver.find_element(By.CSS_SELECTOR, 'input[name="username"]')
    password = driver.find_element(By.CSS_SELECTOR, 'input[name="password"]')
    button = driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
    assert username.is_displayed()
    assert password.is_displayed()
    assert button.is_displayed()