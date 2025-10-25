import time

from selenium.webdriver.common.by import By
from .base_page import BasePage

class ProjectPage(BasePage):
    ALL_TITLES_SECTION = (By.XPATH, "//button[@aria-label='All Titles']")
    PROJECT_CARD = (By.XPATH, "//div[@title='Test automation project']")
    DETAILS_TAB = (By.ID, "detailsSection")
    VIDEOS_TAB = (By.ID, "videosSection")
    LOGOUT_BUTTON = (By.ID, "signOutSideBar")
    SIGN_IN_BUTTON = (By.XPATH, "//button[@type='submit']")

    def go_to_project(self):
        self.wait_for_visible(self.ALL_TITLES_SECTION)
        all_titles = self.wait_for_clickable(self.ALL_TITLES_SECTION)
        all_titles.click()
        #select project card
        self.wait_for_visible(self.PROJECT_CARD)
        proj = self.wait_for_clickable(self.PROJECT_CARD)
        proj.click()

    def click_details_tab(self):
        tab = self.wait_for_clickable(self.DETAILS_TAB)
        tab.click()

    def click_videos_tab(self):
        video_tab = self.wait_for_clickable(self.VIDEOS_TAB)
        video_tab.click()

    def logout(self):
        time.sleep(6)  # wait for default frame
        btn = self.wait_for_clickable(self.LOGOUT_BUTTON)
        btn.click()
        time.sleep(1)
        self.wait_for_visible(self.SIGN_IN_BUTTON)

