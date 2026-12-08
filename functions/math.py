# Считает общую норму без активности
def calc_bmr(weight, height, age): # weight - вес в кг, height - рост в см, age - возраст в годах
    bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5 # для мужчины

    return bmr

# Коэффиценты
k_min = 1.2
k_weak = 1.375
k_moderate = 1.55
k_high = 1.725
k_extreme = 1.9
# Считает общую норму с активностями в коэффицентах
def calc_tdee(bmr):
    tdee_min = bmr * k_min
    tdee_weak = bmr * k_weak
    tdee_moderate = bmr * k_moderate
    tdee_high = bmr * k_high
    tdee_extreme = bmr * k_extreme

    return tdee_min, tdee_weak, tdee_moderate, tdee_high, tdee_extreme 

# Считает белки, жиры и углеводы
def calc_pfс(weight, bmr, tdee_min, tdee_max): # weight - вес в кг, bmr, tdee_min, tdee_max - для высчитывания углеводов исходя из белков, жиров и калоража
    protein_min = weight * 1.6 # считает минимальные и максимальные значения для бжу, чтобы был диапазон
    protein_max = weight * 2

    fat_min = weight * 0.8
    fat_max = weight * 1.2

    carbohydrates_bmr_min = (bmr - (protein_min * 4 + fat_min * 9)) / 4 # углеводы от BMR с минимальным БЖ
    carbohydrates_bmr_max = (bmr - (protein_max * 4 + fat_max * 9)) / 4 # углеводы от BMR с максимальным БЖ

    carbohydrates_tdee_min = (tdee_min - (protein_min * 4 + fat_min * 9)) / 4 # углеводы от TDEE с минимальными K и БЖ
    carbohydrates_tdee_max = (tdee_max - (protein_max * 4 + fat_max * 9)) / 4 # углеводы от TDEE с максимальными K и БЖ

    return (
        protein_min, protein_max,
        fat_min, fat_max,
        carbohydrates_bmr_min, carbohydrates_bmr_max,
        carbohydrates_tdee_min, carbohydrates_tdee_max
    )