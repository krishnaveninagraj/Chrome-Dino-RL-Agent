import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

class DinoGame:
    def __init__(self):
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.driver.get("https://chromedino.com/")
        time.sleep(2)
        self.body = self.driver.find_element(By.TAG_NAME, "body")

    def start_game(self):
        self.body.send_keys(Keys.SPACE)

    def jump(self):
        self.body.send_keys(Keys.SPACE)

    def duck(self):
        self.body.send_keys(Keys.ARROW_DOWN)

    def is_crashed(self):
        # Returns True if the Dino hit something
        return self.driver.execute_script("return Runner.instance_.crashed")

    def get_score(self):
        return self.driver.execute_script("return Runner.instance_.distanceMeter.getActualDistance(Runner.instance_.distanceMeter.distance)")

    def get_obstacle_distance(self):
        # This JavaScript snippet finds the distance to the next cactus/bird
        return self.driver.execute_script("""
            if (Runner.instance_.horizon.obstacles.length > 0) {
                return Runner.instance_.horizon.obstacles[0].xPos;
            } else {
                return 600; // No obstacle in sight
            }
        """)

    def stop(self):
        self.driver.quit()