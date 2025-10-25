from selenium.webdriver.common.by import By
from .base_page import BasePage

class LoginPage(BasePage):
    PIN_INPUT = (By.ID, "pin")
    ENTER_BUTTON = (By.XPATH, "//button[@type='submit']")
    REJECT_ALL = (By.XPATH, "//button[contains(., 'Reject All')]")


    def open(self, url):
        self.driver.get(url)
        try:
            reject_btn = self.wait_for_clickable(self.REJECT_ALL)
            reject_btn.click()
        finally:
            pass

    def login_with_pin(self, pin):
        # wait and set PIN
        pin_field = self.wait_for_visible(self.PIN_INPUT)
        pin_field.clear()
        pin_field.send_keys(pin)
        # click sign in
        btn = self.wait_for_clickable(self.ENTER_BUTTON)
        btn.click()
