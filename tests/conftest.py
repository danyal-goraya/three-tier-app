import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

APP_URL = os.environ.get("APP_URL", "http://localhost")


@pytest.fixture
def driver():
    opts = Options()
    opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--window-size=1280,900")
    d = webdriver.Chrome(options=opts)
    d.implicitly_wait(5)
    d.get(APP_URL)
    yield d
    d.quit()
