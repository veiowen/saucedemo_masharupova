import allure
from pages.login_page import LoginPage


@allure.feature("Login")
def test_successful_login(driver):
    page = LoginPage(driver)
    page.open_login()
    page.login("standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url


@allure.feature("Login")
def test_login_wrong_password(driver):
    page = LoginPage(driver)
    page.open_login()
    page.login("standard_user", "wrong_password")

    assert "do not match" in page.get_error_text()


@allure.feature("Login")
def test_locked_out_user(driver):
    page = LoginPage(driver)
    page.open_login()
    page.login("locked_out_user", "secret_sauce")

    assert "locked out" in page.get_error_text()


@allure.feature("Login")
def test_login_empty_fields(driver):
    page = LoginPage(driver)
    page.open_login()
    page.login_with_empty_fields()

    assert "Username is required" in page.get_error_text()


@allure.feature("Login")
def test_performance_glitch_user(driver):
    page = LoginPage(driver)
    page.open_login()
    page.login("performance_glitch_user", "secret_sauce")

    page.wait_url_contains("inventory.html")
    assert "inventory.html" in driver.current_url
