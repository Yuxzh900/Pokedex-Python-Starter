# ============================================================
# Python Exam: Anime Data (Jikan.json)
# Name: ______________________    Date: ______________
# ============================================================
# Keep Jikan.json in the same folder as this file.
# Write your code in the space under each question.
# Use print() so your output is visible.

import json

with open("Jikan.json", "r", encoding="utf-8") as f:
    data = json.load(f)

anime_list = data["data"]   # a list of 25 anime (each one is a dictionary)


# ------------------------------------------------------------
# Q1. Filtering and counting
# Print the title and score of every anime with a score
# greater than 9.0. Then print how many there were.
# ------------------------------------------------------------

def filter():
    x = 0
    for anime in data["data"]:
        if anime["score"] > 9.0:
            print(anime["title"]),print(anime["score"])
            x+=1
    print(x)
#filter()


# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average score of all the anime
# in the list. Round the answer to 2 decimal places.
# ------------------------------------------------------------

def accumulator():
    animeave = 0
    for anime in data["data"]:
        animeave += anime["score"]
    animeave = animeave / 25
    print("%.2f" % animeave)
#accumulator()



# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the title and episode count of the anime that has the
# most episodes.
# Hint: look closely at the "episodes" values. Does every
# anime have a number?
# ------------------------------------------------------------

def maxium():
    max = 0
    for anime in data["data"]:
        try:
            if anime["episodes"] > max:
                max = anime["episodes"]
        except TypeError: 
            continue
    print(max)
#maxium()


# ------------------------------------------------------------
# Q4. Nested lists
# Each anime has a "genres" list. Each item in that list is a
# dictionary with a "name" key (for example, "Comedy").
# Print the title of every anime that has the genre "Comedy".
# ------------------------------------------------------------

def genre():
    for anime in data["data"]:
        for genre in anime["genres"]:
            if genre["name"] == "Comedy":
                print(anime["title"])
genre()


