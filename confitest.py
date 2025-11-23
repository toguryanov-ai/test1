import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selene.support.shared import browser
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="function", autouse=True)
def setup_browser():
    # Настраиваем Chromedriver через webdriver_manager
    service = Service(ChromeDriverManager(version="142.0.7444.175").install())

    options = webdriver.ChromeOptions()
    # Опции для стабильного запуска браузера
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--remote-allow-origins=*")
    # options.add_argument("--headless")  # если хочешь запуск без окна

    driver = webdriver.Chrome(service=service, options=options)

    browser.set_driver(driver)
    browser.config.base_url = "https://demoqa.com/automation-practice-form"
    browser.config.window_width = 1400
    browser.config.window_height = 1000

    yield browser
    driver.quit()
