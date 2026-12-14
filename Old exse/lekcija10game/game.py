import json 
import datetime
import random

secret = random.randint(1, 30)
attemps = 0

print("GUESS THE SECRET NUMBER!")
username = input("What is your username: ")

with open("history.json", "r") as history_file:
    game_list = json.loads(history_file.read())

while True:
    guess= int(input("Enter your guess: "))
    attemps += 1

    if secret == guess:
        game_list.append({"attemps": attemps, "date": str(datetime.datetime.now()), "username": username, "secret_number": secret})

        with open("history.json", "w") as history_file:
            history_file.write(json.dumps(game_list))


        print(f"Bravo! {username} Attempts needed: {attemps}. ")
        break

    elif secret > guess:
        print("Wrong try with bigger numbers...")

    elif secret < guess:
        print("Wrong try with smaller numbers...")
