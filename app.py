import json
import json
## Open the JSON file of pokemon data
pokedex = open("./pokedex.json", encoding="utf8")
moves = open("./moves.json", encoding="utf8")
## create variable "data" that represents the enitre pokedex list
data = json.load(pokedex)
pokemonmoves = json.load(moves)


# Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.

# Add a language choice feature and print the pokemons name based on the user input

# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that type inform the user

# Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, Charmeleon and Charizard. 
# Make the user aware if no pokemon was found. 


#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!


# def pokedex():
#     lang = input("Choose the language you want to use. The options are English, Japanese, Chinese, French.").lower()
#     for pokemon in data:
#         print(pokemon["name"][lang])

# pokedex()

def findtype():
    pokemonfindtype = []
    print("Type the same type if you want to find a monotype pokemon.")
    type1 = input("Type the frist type you want pokemon for.").capitalize()
    type2 = input("Type the second type you want pokemon for.").capitalize()
    for pokemon in data:
        if type1 in pokemon["type"] and type2 in pokemon["type"]:
            pokemonfindtype.append(pokemon["name"]["english"])
    if len(pokemonfindtype) == 0:
            print("Nothing found")
    else: print(pokemonfindtype)
findtype()

# def findname():
#     pokemonfindname = []
#     findname = input("Type to find pokemon name matches.")
#     for pokemon in data:
#         if findname in pokemon["name"]["english"]:
#             pokemonfindname.append(pokemon["name"]["english"])
#     if len(pokemonfindname) == 0:
#         print("No Match Found!")
#     else: print(pokemonfindname)
# findname()

# def movefinder():
#     pokemonmovefind = []
#     typeamount = input("How many types does your pokemon have? 1 or 2?")
#     if typeamount == "1":
#         type1a = input("What type is your pokemon")
#         for pokemon in pokemonmoves:
#             if type1a in pokemon["type"]:
#                 pokemonmovefind.append(pokemon["ename"])
#     if typeamount == "2":
#         type2a = input("What is the first type of your pokemon")
#         type2b = input("What is the second type of your pokemon")
#         for pokemon in pokemonmoves:
#             if type2a in pokemon["type"]:
#                 pokemonmovefind.append(pokemon["ename"])
#             elif type2b in pokemon["type"]:
#                 pokemonmovefind.append(pokemon["ename"])
#     print(pokemonmovefind)
# movefinder()