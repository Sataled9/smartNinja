# Definicija Funkcje s parametrom (INPUT)
def say_hello(name):
    # Koda Funkcije
    print(f"Hello, {name}!")
# "Function call" - klic
"""
    say_hello(Roberto)
    say_hello(Nedim)
    say_hello(Snježana)
    say_hello(Domen)
"""
# Definicija nove funkcije s parametrom (OUTPUT)
def say_goodbye(name):
    #koda funkcije
    return f"Gootbay, {name}"
message = say_goodbye("Domen")

print(message)