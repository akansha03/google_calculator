import pytest
from utils.driver_factory import get_driver
import time
from utils.config import AppConfig

@pytest.fixture(scope="module")
def driver():
    """
    Creates a new driver instance for each test function.
    """
    driver = get_driver()
    yield driver

    try:
        driver.terminate_app(AppConfig.APP_PACKAGE)
        time.sleep(1)
    except Exception as e:
        print(f"Note: Could not terminate app - {e}")
    finally:
        driver.quit()        