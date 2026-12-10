# Считает общую норму без активности
def calc_bmr(weight, height, age): # weight - вес в кг, height - рост в см, age - возраст в годах
    return (10 * weight) + (6.25 * height) - (5 * age) + 5 # для мужчины

# Коэффиценты
k_min = 1.2
k_weak = 1.375
k_moderate = 1.55
k_high = 1.725
k_extreme = 1.9
# Считает общую норму с активностями в коэффицентах
def calc_tdee(bmr):
    tdee_minimal = bmr * k_min
    tdee_weak = bmr * k_weak
    tdee_moderate = bmr * k_moderate
    tdee_high = bmr * k_high
    tdee_extreme = bmr * k_extreme

    return tdee_minimal, tdee_weak, tdee_moderate, tdee_high, tdee_extreme

# Считает белки, жиры и углеводы
def calc_pfc(weight, bmr, tdee_min, tdee_max): # weight - вес в кг, bmr, tdee_min, tdee_max - для высчитывания углеводов исходя из белков, жиров и калоража 
    protein = weight * 2 # считает минимальные и максимальные значения для БЖУ, чтобы был диапазон

    fat = weight * 1

    carbohydrates_bmr = (bmr - (protein * 4 + fat * 9)) / 4 # углеводы от BMR

    carbohydrates_tdee_min = (tdee_min - (protein * 4 + fat * 9)) / 4 # углеводы от TDEE с минимальными K
    carbohydrates_tdee_max = (tdee_max - (protein * 4 + fat * 9)) / 4 # углеводы от TDEE с максимальным K

    return (
        protein,
        fat,
        carbohydrates_bmr, carbohydrates_tdee_min, carbohydrates_tdee_max
    )

def calc_water(weight): # количество воды в день. weight - вес в кг
    ml35 = weight * 35
    ml45 = weight * 45

    return ml35, ml45