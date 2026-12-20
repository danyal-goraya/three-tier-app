from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_page_title(driver):
    print("Title:", driver.title)
    assert "3-Tier DevOps Demo - Task Manager" in driver.title


def test_heading_shows_student_name(driver):
    heading = driver.find_element(By.TAG_NAME, "h1").text
    print("Heading:", heading)
    assert "Danyal Ahmad" in heading and "FA23-BCS-075" in heading


def test_backend_and_database_connected(driver):
    WebDriverWait(driver, 15).until(
        EC.text_to_be_present_in_element((By.ID, "status"), "connected"))
    assert "Database: connected" in driver.find_element(By.ID, "status").text
