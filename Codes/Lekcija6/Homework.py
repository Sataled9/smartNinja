#Homework 8.2 

# Variable called "secret", range between 1 and 20 
"""
secret = 12 #intiger ker je brez navednic

# FOR (for-in) LOOP
for x in range(3): # trikrat ponivi to kodo (spodaj pa z tipko TAB se premakne vse v desno in je v zanki(loop))

    #Users guess in a variabel called guess
    guess = int(input("Enter your guess: ")) # "12" rešitev oziroma (string) -> (intiger)
    #guess = int(guess)

    #Check if your secret is equal to users secret 
    if secret == guess:
        print("You ̌ve guessed it - congratulation!")
        break #stem prekinemo igro oz enkrat ko najde število se zanka zakluči. "recursia"

    else:
        print("Sorry, your guess is not correct ... try again!")
"""
import json
import datetime
import random

name = input("What is your name? ")
secret = random.randint(1, 20)

attemps = 0

wrong_guesses = []

#secret = 12 #intiger ker je brez navednic



# Whaile Loop + keyword BRAKE
#while secret_not_found == True:

while True:

 #Users guess in a variabel called guess
    guess = int(input("Enter your guess: ")) # "12" rešitev oziroma (string) -> (intiger)
    #guess = int(guess)
    attemps += 1

    #Check if your secret is equal to users secret 
    if secret == guess:
        print("You ̌ve guessed it - congratulation!" )
        #print(f"Secret number was {secret}. ")
        print(f"attemps needet... {attemps}. ")
        break #stem prekinemo igro oz enkrat ko najde število se zanka zakluči. "recursia"

    elif secret > guess:
        print("Your guess is nt correct ... try smomething bigger!")
        wrong_guesses.append(guess)

    elif secret < guess:
        print("Your guess is not correct ...try something smaller!")
        wrong_guesses.append(guess)
    else:
        print("Sorry, your guess is not correct ... try again!")
try:
    with open("score_list.txt", "r") as score_file:
        score_list = json.loads(score_file.read())
except FileNotFoundError:
    score_list = []

score_data = {
        "name": name,
        "secret_number": secret,
        "attemps": attemps,
        "date": str(datetime.datetime.now()),
        "wrong_guesses": wrong_guesses,
    }
score_list.append(score_data)

with open("score_list.txt", "w") as score_file:
    score_file.write(json.dumps(score_list))
top_scores = sorted(score_list, key=lambda 
                    score: score["attemps"])[:3]

for score in top_scores:
     print(f"{score["name"]}: {score["attemps"]} attempts, secret {score["secret_number"]}, {score["date"]}")

#for score in score_list:
        #print(f"{score['name']}: {score['attemps']} attempts, secret {score['secret_number']}, {score['date']}")