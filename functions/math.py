# Считает общую норму без активности
def calc_bmr(weight, height, age): # weight - вес в кг, height - рост в см, age - возраст в годах
    global bmr

    bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5 # для мужчины

# Коэффиценты
k_min = 1.2
k_weak = 1.375
k_moderate = 1.55
k_high = 1.725
k_extreme = 1.9
# Считает общую норму с активностями в коэффицентах
def calc_tdee(bmr):
    global tdee_min, tdee_weak, tdee_moderate, tdee_high, tdee_extreme

    tdee_min = bmr * k_min
    tdee_weak = bmr * k_weak
    tdee_moderate = bmr * k_moderate
    tdee_high = bmr * k_high
    tdee_extreme = bmr * k_extreme

# Считает белки, жиры и углеводы
def calc_pfс(weight, bmr, tdee_min, tdee_max): # weight - вес в кг, bmr, tdee_min, tdee_max - для высчитывания углеводов исходя из белков, жиров и калоража
    global protein_min, protein_max,
    global fat_min, fat_max,
    global carbohydrates_bmr_min, carbohydrates_bmr_max,
    global carbohydrates_tdee_min, carbohydrates_tdee_max
    
    protein_min = weight * 1.6 # считает минимальные и максимальные значения для БЖУ, чтобы был диапазон
    protein_max = weight * 2

    fat_min = weight * 0.8
    fat_max = weight * 1.2

    carbohydrates_bmr_min = (bmr - (protein_min * 4 + fat_min * 9)) / 4 # углеводы от BMR с минимальным БЖ
    carbohydrates_bmr_max = (bmr - (protein_max * 4 + fat_max * 9)) / 4 # углеводы от BMR с максимальным БЖ

    carbohydrates_tdee_min = (tdee_min - (protein_min * 4 + fat_min * 9)) / 4 # углеводы от TDEE с минимальными K и БЖ
    carbohydrates_tdee_max = (tdee_max - (protein_max * 4 + fat_max * 9)) / 4 # углеводы от TDEE с максимальными K и БЖ