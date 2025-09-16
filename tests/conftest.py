import pytest
import uuid
import random
import string
from selenium import webdriver
from curl import *
from locators import Locators
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from generation_ep import EmailPasswordGenerator
from data import Credantial
import time, os


@pytest.fixture
def driver():
    d = webdriver.Chrome()
    d.maximize_window()
    yield d
    if os.getenv("DEBUG_PAUSE") == "1":
        print("паузa 30 сек для осмотра")
        time.sleep(30)
    d.quit()

@pytest.fixture
def start_from_login_page(driver):
    login_page = login_site
    driver.get(login_page)

    driver.find_element(*Locators.field_email).send_keys(Credantial.email)
    driver.find_element(*Locators.field_password).send_keys(Credantial.password)
    driver.find_element(*Locators.button_entrance).click()

    return driver

@pytest.fixture
def start_from_recovery_page(driver):
    login_page = login_site
    driver.get(login_page)

    driver.find_element(*Locators.FORGOT_LINK).click()

    WebDriverWait(driver, 6).until(EC.visibility_of_element_located(Locators.inscription_button_entrance))

    driver.find_element(*Locators.inscription_button_entrance).click()

    driver.find_element(*Locators.field_email).send_keys(Credantial.email)
    driver.find_element(*Locators.field_password).send_keys(Credantial.password)
    driver.find_element(*Locators.button_entrance).click()

    return driver

@pytest.fixture
def start_from_main_page(driver):
    main_page = main_site
    driver.get(main_page)

    driver.find_element(*Locators.button_personal_area).click()

    driver.find_element(*Locators.button_entrance).click()

    driver.find_element(*Locators.field_email).send_keys(Credantial.email)
    driver.find_element(*Locators.field_password).send_keys(Credantial.password)
    driver.find_element(*Locators.button_entrance).click()

    return driver

@pytest.fixture
def start_from_register_page(driver):
    register_page = register_site
    driver.get(register_page)

    driver.find_element(*Locators.inscription_button_entrance).click()

    driver.find_element(*Locators.field_email).send_keys(Credantial.email)
    driver.find_element(*Locators.field_password).send_keys(Credantial.password)
    driver.find_element(*Locators.button_entrance).click()

    return driver

@pytest.fixture
def start_from_main_not_login(driver):
    login_page = login_site
    driver.get(login_page)

    return driver

@pytest.fixture
def start_from_site_not_login(driver):
    login_page = main_site
    driver.get(login_page)

    return driver

def _rand_str(n=6):
    import string, random
    return ''.join(random.choices(string.ascii_letters, k=n))

@pytest.fixture
def new_user():
    name = f"user_{_rand_str()}_{uuid.uuid4().hex[:4]}"
    email = f"qa_{uuid.uuid4().hex[:6]}@example.test"
    password = f"P@ss_{uuid.uuid4().hex[:6]}"
    return {"name": name, "email": email, "password": password}