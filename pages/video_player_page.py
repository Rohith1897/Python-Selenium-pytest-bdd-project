from selenium.webdriver.common.by import By
from .base_page import BasePage
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class VideoPlayerPage(BasePage):
    PLAY_BUTTON = (By.XPATH, "//button[@aria-label='Play Video']")
    SETTINGS_ICON = (By.CSS_SELECTOR, ".jw-icon-settings")

    def play_video(self):
        video = self.wait_for_visible(self.PLAY_BUTTON)
        video.click()
        time.sleep(3)#waiting to start play

    def pause_video(self):
        iframe = self.driver.find_element(By.ID, "video_player")
        self.driver.switch_to.frame(iframe)
        try:
            state = self.driver.execute_script("return jwplayer().getState();")
            if state == "playing":
                self.driver.execute_script("jwplayer().pause();")
                time.sleep(1)
        except Exception as e:
            raise Exception("Pause is not performed") from e

    def set_volume_percent(self, percent: int = 50):
        time.sleep(2)
        try:
            actions = ActionChains(self.driver)
            # 1. Hover over volume icon
            volume_icon = self.wait.until(
                lambda d: d.find_element(By.CSS_SELECTOR, ".jw-icon-volume")
            )
            actions.move_to_element(volume_icon).perform()
            self.driver.execute_script(f"jwplayer().setVolume({percent});")
            return True
        except Exception as e:
            raise Exception("Volume is not set") from e


    def change_resolution(self, label: str):
        if label == "720p":
            actions = ActionChains(self.driver)
            volume_icon = self.wait.until(
                lambda d: d.find_element(By.CSS_SELECTOR, ".jw-icon-volume")
            )
            actions.move_to_element(volume_icon).perform()

        try:
            #Click settings
            settings = self.wait.until(EC.element_to_be_clickable(self.SETTINGS_ICON))
            settings.click()
            time.sleep(1)  # wait for menu animation
            # Find the resolution button by aria-label
            xpath = f"//button[@aria-label='{label}']"
            target = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            target.click()
            time.sleep(1)
        except Exception as e:
            raise Exception("Error: ", e)

    def click_continue_watching(self):
        try:
            state = self.driver.execute_script("return jwplayer().getState();")
            if state != "playing":
                self.driver.execute_script("jwplayer().play();")
        except Exception as e:
            raise Exception("Error: ", e)

    def press_back(self):
        state = self.driver.execute_script("return jwplayer().getState();")
        if state == "playing":
            self.driver.execute_script("jwplayer().pause();")
        self.driver.switch_to.default_content()
        time.sleep(1)
        self.driver.back()
        time.sleep(1)
