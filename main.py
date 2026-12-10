from functions.functions import clear_cons
from functions.math import *

clear_cons()

while True:
    print("Введите вес в кг, рост в см, возраст в годах:")
    
    weight = input()
    height = input()
    age = input()

    try:
        weight = float(weight)
        height = float(height)
        age = float(age)

        break
    except ValueError:
        clear_cons()
        print("Вы ввели не число!")

bmr = calc_bmr(weight, height, age)
tdee_minimal, tdee_weak, tdee_moderate, tdee_high, tdee_extreme = calc_tdee(bmr)
tdee_min = tdee_minimal
tdee_max = tdee_extreme
protein_min, protein_max, fat_min, fat_max, carbohydrates_bmr_min, carbohydrates_bmr_max, carbohydrates_tdee_min, carbohydrates_tdee_max = calc_pfc(weight, bmr, tdee_min, tdee_max)

print(bmr)
print(tdee_min, tdee_max)
print(protein_min, protein_max, fat_min, fat_max, carbohydrates_bmr_min, carbohydrates_bmr_max, carbohydrates_tdee_min, carbohydrates_tdee_max)