Feature: Automate video playback and controls on Indeed demo

  Scenario: Full playback flow as per assignment
    Given the user opens the FYC platform
    When the user logs in with PIN "WVMVHWBS"
    And the user navigates to the Test Automation Project
    And the user switches to the Details tab and waits
    And the user returns to the Videos tab
    And the user plays the video for 10 seconds and pauses
    And the user resumes playback using Continue Watching
    And the user sets volume to 50 percent
    And the user changes resolution to "480p" then back to "720p"
    And the user pauses the video and navigates back
    Then the user logs out
