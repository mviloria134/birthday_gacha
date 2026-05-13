import time

from selenium import webdriver
from selenium.webdriver.common.by import By

import json

class ProsekaSongsScraper:
    def scrape(self):
        self.songs = {
            "VIRTUAL SINGER": [],
            "Leo/need": [],
            "MORE MORE JUMP!": [],
            "Vivid BAD SQUAD": [],
            "Wonderlands×Showtime": [],
            "25-ji, Nightcord de.": [],
            "Other": []
        }
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(2)
        self.driver.get("https://www.sekaipedia.org/wiki/Database:Songs")

        time.sleep(1)

        # find relevant elements for search
        buttons = self.driver.find_elements(By.CSS_SELECTOR, '[role="button"]')
        checkboxes = self.driver.find_elements(By.CSS_SELECTOR, '[type="checkbox"]')
        search_button = self.driver.find_element(By.CSS_SELECTOR, "button")

        # initial filter setup
        for button in buttons:
            if button.get_attribute("innerText") == "Commissioned":
                button.click()
                break

        for i in range(9):
            if i != 1:
                checkboxes[i].click()

        search_button.click()
        time.sleep(2)

        self.get_songs()
        with open('proseka_songs.json', 'w', encoding='utf-8') as file:
            json.dump(self.songs, file, ensure_ascii=False)

    def get_songs(self):
        song_rows = (
            self.driver.find_element(By.ID, "song-results")
            .find_element(By.CSS_SELECTOR, "tbody")
            .find_elements(By.CSS_SELECTOR, "tr")
        )
        for row in song_rows:
            table_data = row.find_elements(By.CSS_SELECTOR, "td")
            song_title = (
                table_data[2].find_element(By.CSS_SELECTOR, "a").get_attribute("title")
            )
            
            lis = table_data[3].find_elements(By.CSS_SELECTOR, 'li')
            li_len = len(lis)
            song_group = "Other" if (li_len > 1 and li_len != 2) else lis[0].get_attribute("textContent")
            self.songs[song_group].append(song_title)
            
prsk_scraper = ProsekaSongsScraper()
prsk_scraper.scrape()