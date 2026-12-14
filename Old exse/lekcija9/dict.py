# slovar {} (dictionary)

box_list = [20, 30, 45]

# Par - Ključ(key): Vrednost(value) 
box_dict = {"height_cm":20, "width_cm": 30, "lenght_cm": 45}

box_dict["height_cm"] = 40

# dodjanje elemnta v slovar
box_dict["weight_kg"] = 3

# Odstranjevanje elementa iz slovarja
box_dict.pop("lenght_cm")

# za testirat kako dela program
print(box_dict["height_cm"])

print(box_dict.get("width_cm"))

print(box_dict)



