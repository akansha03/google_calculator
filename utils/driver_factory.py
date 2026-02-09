import os
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from utils.config import AppConfig

def get_driver():
    options = UiAutomator2Options()
    options.platform_name = AppConfig.PLATFORM_NAME
    options.device_name = AppConfig.DEVICE_NAME
    options.udid = AppConfig.UDID
    options.automation_name = AppConfig.AUTOMATION_NAME
    options.app_package = AppConfig.APP_PACKAGE
    options.app_activity = AppConfig.APP_ACTIVITY

    options.no_reset = True
    options.full_reset = False
    options.skip_unlock = True

    options.new_command_timeout = 300
    options.auto_grant_permissions = True

   
    driver = webdriver.Remote(AppConfig.APPIUM_SERVER, options=options)
    driver.implicitly_wait(10)
    return driver
