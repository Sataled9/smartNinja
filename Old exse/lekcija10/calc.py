#12.1
def calculate_sum(num1, num2):
    result = num1 + num2
    return result

"""
#daljši korak
sum = calculate_sum(5, 5)
print(sum)
"""

#krajši korak 
print(calculate_sum(12, 8))

#12.2
def get_cube(num):
    return num*num*num


print(get_cube(2))
print(get_cube(3))
print(get_cube(5))
print(get_cube(10))

#12.3
def calculate_steps(distance_m, step_lenght_m):
    return int(distance_m/step_lenght_m)

morning_walk = calculate_steps(5000, 0.8)

print(f"Steps made on morning walk: {morning_walk}")

#preberi še enkrat skripto o funkciah in naredi sam kakšno novo funkcijio, plus naologo ki pa boste skupaj naredili