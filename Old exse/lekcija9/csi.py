# Solution by Raphael Assa, SmartNinja instructor from Belgium

# first we need to put our given data into a suitable data-structure
# in this case we use dictionaries to map human properties to their respective dna-sequence
gender = {"female" : "TGAAGGACCTTC", "male" : "TGCAGGAACTTC"}
race = {"white" : "AAAACCTCA", "black" : "CGACTACAG", "asian" : "CGCGGGCCG"}
hair = {"black" : "CCAGCAATCGC", "brown" : "GCCAGTGCCG", "blonde" : "TTAGCTATCGC"}
eyes = {"blue" : "TTGTGGTGGC", "green" : "GGGAGGTGGC", "brown" : "AAGTAGTGAC"}
face = {"square" : "GCCACGG", "round" : "ACCACAA", "oval" : "AGGCCTCA"}

# map each person to a list of properties describing the person at hand...
# mind that the order of properties in the list is important
people = {"Eva" : ["female", "white", "blonde", "blue", "oval"],
          "Larisa" : ["female", "white", "brown", "brown", "oval"],
          "Matej" : ["male", "white", "black", "blue", "oval"],
          "Miha" : ["male", "white", "brown", "green", "square"]}


# read the dna file 
with open("dna.txt", "r") as dna_file:
    dna = dna_file.read()
    print(dna)

# description of our suspect
suspect = []

for g in gender: 
    if gender[g] in dna:
        suspect.append(g)
        print(f"Suspect is {g} ...")

for r in race:
    if race[r] in dna:
        suspect.append(r)
        print(f"Suspect is {r} ...")

for h in hair:
    if hair[h] in dna:
        suspect.append(h)
        print(f"Suspect is {h} hair...")

for e in eyes:
    if eyes[e] in dna:
        suspect.append(e)
        print(f"suspect is {e} eyes...")

for f in face:
    if face[f] in dna:
        suspect.append(e)
        print(f"Suspect is {f} face...")

for p in people:
    if people[p] == suspect:
        print(f"Suspect we are looking for is {p}!")
        break