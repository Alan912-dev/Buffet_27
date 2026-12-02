import requests
name = input("Which pokemon you want to learn about? ")
pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/" + name).json()
print("Name: " + pokemon["name"])
print("Base experience: " + str(pokemon["base_experience"]))
print("Height: " + str(pokemon["height"]))
print("Weight: " + str(pokemon["weight"]))
print("Order: " + str(pokemon["order"]))
# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer


