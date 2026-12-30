"""Isolated Selenium tests against a local sample checkout page."""
from pathlib import Path
import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
    def open(self):
        self.driver.get(Path(__file__).with_name("checkout.html").resolve().as_uri())
    def add(self):
        self.driver.find_element(By.ID, "add").click()
    def submit(self, name):
        self.driver.find_element(By.ID, "name").send_keys(name)
        self.driver.find_element(By.ID, "checkout").click()
    def message(self, expected):
        return WebDriverWait(self.driver, 5).until(
            EC.text_to_be_present_in_element((By.ID, "status"), expected)
        )

@pytest.fixture
def checkout(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    if os.getenv("CONTAINER_BROWSER") == "1":
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    driver.set_window_size(1280, 800)
    page = CheckoutPage(driver)
    page.open()
    yield page
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        Path("artifacts").mkdir(exist_ok=True)
        driver.save_screenshot(f"artifacts/{request.node.name}.png")
    driver.quit()

def test_success(checkout):
    checkout.add()
    checkout.submit("Demo customer")
    assert checkout.message("Order confirmed")

def test_empty_cart(checkout):
    checkout.submit("Demo customer")
    assert checkout.message("Add an item")

def test_required_name(checkout):
    checkout.add()
    checkout.submit("")
    assert checkout.message("Enter your name")

def test_add_two_items(checkout):
    checkout.add()
    checkout.add()
    assert checkout.driver.find_element(By.ID, "count").text == "2"

