import random
import json

# data loading

# load proseka songs
# extracted from sekaipedia's song database
with open("proseka_songs.json", encoding="utf-8") as proseka_songs_file:
    proseka_songs = json.load(proseka_songs_file)
proseka_songs_file.close()

# load paralive songs
# extracted manually from the paralive wiki
# not worth scraping discography page for now due to how easy it is to copy/paste info from each group's page
# can possibly be a project in the future
with open("paralive_songs.json", encoding="utf-8") as paralive_songs_file:
    paralive_songs = json.load(paralive_songs_file)
paralive_songs_file.close()


# helper functions
def choose_songs(song_list: dict, number_of_songs: int = 3):
    for i in range(number_of_songs):
        random_group = random.choice(list(song_list.keys()))
        print(f"{random_group:<23}{random.choice(song_list[random_group])}")


def print_line_break():
    print("--------------------------------------------------")