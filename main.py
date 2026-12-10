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

        clear_cons()
        break
    except ValueError:
        clear_cons()
        print("Вы ввели не число!")

bmr = calc_bmr(weight, height, age)
tdee_minimal, tdee_weak, tdee_moderate, tdee_high, tdee_extreme = calc_tdee(bmr)
tdee_min = tdee_minimal
tdee_max = tdee_extreme
protein, fat, carbohydrates_bmr, carbohydrates_tdee_min, carbohydrates_tdee_max = calc_pfc(weight, bmr, tdee_min, tdee_max)
water_35ml, water_45ml = calc_water(weight)

print("***Ваши суточная норма КБЖУ и воды***")
print("")
print(f"Минимальные калории только организма: {bmr}")
print(f"Минимальные и максимальные калории: {carbohydrates_tdee_min} - {carbohydrates_tdee_max}")
print("")
print(f"Белки: {protein}")
print(f"Жиры: {fat}")
print(f"Углеводы: {carbohydrates_bmr}, {carbohydrates_tdee_min} - {carbohydrates_tdee_max}")
print("")
print(f"Потребление воды: {water_35ml} - {water_45ml}")
print("")
print("Минимальная вода за день - вода в дни тренировок")
print("Первое число: углеводы от минимальных калорий. Второе - третье: от минимальных калорий до максимальных")
print("Калории считаются по коэффицентам. Они зависят от уровня активности. Всего их пять: минимальный, слабый, умеренный, высокий, экстремальный.")
print(f"Минимальный: {tdee_min}, Слабый: {tdee_weak}, Умеренный: {tdee_moderate}, Высокий: {tdee_high}, Экстремальный: {tdee_extreme}")