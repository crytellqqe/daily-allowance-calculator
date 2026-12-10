from functions.functions import clear_cons
from functions.math import *

clear_cons()

while True:
    print("Введите вес в кг, рост в см, возраст в годах:")
    
    weight = input()
    height = input()
    age = input()

    try:
        weight = int(weight)
        height = int(weight)
        age = int(age)

        break
    except ValueError:
        clear_cons()
        print("Вы ввели не число!")

bmr = calc_bmr(weight, height, age)
print(bmr)