import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


def task_titles(driver):
    return [li.find_element(By.TAG_NAME, "span").text
            for li in driver.find_elements(By.CSS_SELECTOR, "#task-list li")]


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
    for li in driver.find_elements(By.CSS_SELECTOR, "#task-list li"):
        if li.find_element(By.TAG_NAME, "span").text == title:
            li.find_element(By.CLASS_NAME, "delete-btn").click()
            break
    WebDriverWait(driver, 10).until(lambda d: title not in task_titles(d))
    assert title not in task_titles(driver)
