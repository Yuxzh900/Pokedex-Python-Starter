# ============================================================
# Python Exam: Movies (movies.json)
# Name: ______________________    Date: ______________
# ============================================================
# Keep movies.json in the same folder as this file.
# Write your code in the space under each question.
# Use print() so your output is visible.

import json

with open("movies.json", "r", encoding="utf-8") as f:
    movies = json.load(f)   # a list of 14,117 movies (each one is a dictionary)


# ------------------------------------------------------------
# Q1. Filtering and counting
# Each movie has a "cast" list of actor names.
# Print the title, year, and number of cast members of every
# movie that has more than 45 people in its cast.
# Then print how many movies there were.
# Hint: len() tells you how long a list is.
# ------------------------------------------------------------

def filter():
    movivelist =[]
    for movie in movies:
        if len(movie["cast"]) > 45:
            print(movie["title"])
            print(movie["year"])
            print(len(movie["cast"]))
            movivelist.append(movie["title"])
    print(len(movivelist))
#filter()


# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average "thumbnail_width" of all the
# movies. Round the answer to 2 decimal places.
# Hint: look closely at the movies. Does every movie have a
# thumbnail_width?
# ------------------------------------------------------------

def accumulator():
    x=0
    for movie in movies:
        try:
            x+= movie["thumbnail_width"]
        except KeyError:
            continue
    x = x/len(movies)
    print("%.2f" % x)
#accumulator()


# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the title, year, and cast size of the movie with the
# largest cast.
# ------------------------------------------------------------

def max():
    bmc = None
    mc = 0
    for movie in movies:
        if len(movie["cast"]) > mc:
            mc = len(movie["cast"])
            bmc = movie
    print(bmc["title"], bmc["year"], len(bmc["cast"]))
#max()




# ------------------------------------------------------------
# Q4. Nested lists
# Each movie has a "genres" list (for example, ["Comedy", "Drama"]).
# Print the title and year of every movie that has the genre
# "Western" AND was released in 2020 or later.
# Then print how many there were.
# ------------------------------------------------------------

def list():
    mlist = []
    for movie in movies:
        if "Western" in movie["genres"] and movie["year"] > 2019:
            mlist.append(movie["title"])
    print(len(mlist))
list()


# ------------------------------------------------------------