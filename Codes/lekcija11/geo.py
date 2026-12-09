import random


# Dictionary with countries and their capitals
countries_cities = {
    "Slovenia": "Ljubljana",
    "Austria": "Vienna",
    "Croatia": "Zagreb",
    "Italy": "Rome",
    "Hungary": "Budapest",
    "Belgium": "Brussels",
    "Bulgaria": "Sofia",
    "Cyprus": "Nicosia",
    "Czech Republic": "Prague",
    "Denmark": "Copenhagen",
    "Estonia": "Tallinn",
    "Finland": "Helsinki",
    "France": "Paris",
    "Germany": "Berlin",
    "Greece": "Athens",
    "Ireland": "Dublin",
    "Latvia": "Riga",
    "Lithuania": "Vilnius",
    "Luxembourg": "Luxembourg City",
    "Malta": "Valletta",
    "Netherlands": "Amsterdam",
    "Poland": "Warsaw",
    "Portugal": "Lisbon",
    "Romania": "Bucharest",
    "Slovakia": "Bratislava",
    "Spain": "Madrid",
    "Sweden": "Stockholm"
}

#naredimo iz slovarja > listo da lahko uporabimo knjžnico random in uporabimo index strategijo
def start_quiz():
    # Choose a random county (KEY) from the dictionary
    country = random.choice(list(countries_cities.keys()))

    #Get teh matching value (capital city)
    capital = countries_cities[country]

    #Question for the user player
    print(f"What is the capital city of {country}?")

    # Answar
    answar = input("Answer: ")

    #Check the answar. if answar.strip fix white space 
    if answar.strip.lower() == capital.lower: #vse z malo if answar.lower 
        print("Correct")

    else:
        print(f"Wrong answar! Capital city of {country} is {capital}")

        question = input("Do you play again? (Y/N)")

        if question.upper == "Y" or question.strip().upper() == "YES":
            start_quiz()
        else:
            print("Than you for playing, bye!")
    

start_quiz()