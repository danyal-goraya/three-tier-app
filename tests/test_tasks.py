import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def task_titles(driver):
    # Read the titles in one call so a re-render of the list cannot
    # leave Selenium holding stale element references.
    return driver.execute_script(
        "return [...document.querySelectorAll('#task-list li span')].map(s => s.textContent);")


def add_task(driver, title):
    driver.find_element(By.ID, "task-input").send_keys(title)
    driver.find_element(By.ID, "add-btn").click()
    WebDriverWait(driver, 10).until(lambda d: title in task_titles(d))


def test_add_task(driver):
    title = f"Selenium task {int(time.time())}"
    add_task(driver, title)
    assert title in task_titles(driver)


def test_delete_task(driver):
    title = f"Delete me {int(time.time())}"
    add_task(driver, title)
    delete_btn = (By.XPATH, f"//li[span[text()='{title}']]/button[contains(@class,'delete-btn')]")
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(delete_btn)).click()
    WebDriverWait(driver, 10).until(lambda d: title not in task_titles(d))
    assert title not in task_titles(driver)
