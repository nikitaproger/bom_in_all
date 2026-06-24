import json
import math


# ============================================
# 1. ЗАГРУЗКА ТАБЛИЦЫ МЕНДЕЛЕЕВА
# ============================================

def load_elements(filename="elements.json"):
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)

    periodic_table = {}
    for item in data:
        symbol = item["symbol"]
        periodic_table[symbol] = {
            "name": item["name"],
            "symbol": symbol,
            "atomic_number": item["atomic_number"],
            "atomic_mass": item.get("atomic_mass", 0.0) or 0.0,
            "electronegativity": item.get("electronegativity") or 0.0,
            "melting_point": item.get("melting_point") or 0.0,
            "boiling_point": item.get("boiling_point") or 0.0,
            "enthalpy_oxidation": item.get("enthalpy_oxidation") or 0.0
        }
    return periodic_table


# ============================================
# 2. БАЗА ВЕЩЕСТВ (ХИМИЧЕСКИЙ СОСТАВ)
# ============================================

SUBSTANCES_DB = {
    "вода": {
        "composition": [("H", 11.19), ("O", 88.81)],
        "density": 1.0,
        "boiling_point": 100.0
    },
    "золото": {
        "composition": [("Au", 100)],
        "density": 19.3,
        "boiling_point": 2856.0
    },
    "алюминий": {
        "composition": [("Al", 100)],
        "density": 2.7,
        "boiling_point": 2519.0
    },
    "железо": {
        "composition": [("Fe", 100)],
        "density": 7.87,
        "boiling_point": 2862.0
    },
    "уран": {
        "composition": [("U", 100)],
        "density": 19.1,
        "boiling_point": 4131.0
    },
    "гранит": {
        "composition": [("Si", 28), ("O", 48), ("Al", 8), ("K", 4), ("Na", 4), ("Ca", 8)],
        "density": 2.7,
        "boiling_point": 2200.0
    },
    "дерево": {
        "composition": [("C", 50), ("O", 42), ("H", 6), ("N", 1), ("Ca", 1)],
        "density": 0.6,
        "boiling_point": 300.0
    },
    "бензин": {
        "composition": [("C", 85), ("H", 15)],
        "density": 0.75,
        "boiling_point": 200.0
    },
    "пластик": {
        "composition": [("C", 85), ("H", 14), ("N", 1)],
        "density": 1.2,
        "boiling_point": 400.0
    },
    "стекло": {
        "composition": [("Si", 32), ("O", 53), ("Na", 10), ("Ca", 5)],
        "density": 2.5,
        "boiling_point": 2230.0
    },
    "серебро": {
        "composition": [("Ag", 100)],
        "density": 10.49,
        "boiling_point": 2162.0
    },
    "медь": {
        "composition": [("Cu", 100)],
        "density": 8.96,
        "boiling_point": 2562.0
    },
    "свинец": {
        "composition": [("Pb", 100)],
        "density": 11.34,
        "boiling_point": 1749.0
    },
    "лед": {
        "composition": [("H", 11.19), ("O", 88.81)],
        "density": 0.92,
        "boiling_point": 100.0
    },
    "сера": {
        "composition": [("S", 100)],
        "density": 2.07,
        "boiling_point": 444.6
    },
    "фосфор": {
        "composition": [("P", 100)],
        "density": 1.82,
        "boiling_point": 280.0
    },
    "соль": {
        "composition": [("Na", 39.3), ("Cl", 60.7)],
        "density": 2.16,
        "boiling_point": 1465.0
    },
    "уголь": {
        "composition": [("C", 95), ("H", 3), ("O", 2)],
        "density": 1.5,
        "boiling_point": 4827.0
    },
    "алмаз": {
        "composition": [("C", 100)],
        "density": 3.51,
        "boiling_point": 4827.0
    },
    "водород": {
        "composition": [("H", 100)],
        "density": 0.0000899,
        "boiling_point": -252.87
    },
    "литий": {
        "composition": [("Li", 100)],
        "density": 0.534,
        "boiling_point": 1342.0
    },
    "плутоний": {
        "composition": [("Pu", 100)],
        "density": 19.86,
        "boiling_point": 3232.0
    },
    "бетон": {
        "composition": [("Si", 30), ("O", 50), ("Ca", 10), ("Al", 5), ("Fe", 5)],
        "density": 2.4,
        "boiling_point": 2000.0
    },
    "нефть": {
        "composition": [("C", 85), ("H", 12), ("S", 2), ("N", 1)],
        "density": 0.85,
        "boiling_point": 400.0
    },
    "метан": {
        "composition": [("C", 75), ("H", 25)],
        "density": 0.000657,
        "boiling_point": -161.5
    },
    "аммиак": {
        "composition": [("N", 82), ("H", 18)],
        "density": 0.000771,
        "boiling_point": -33.34
    },
}
ENTHALPY_OXIDATION = {
    "H": 142.0, "C": 32.8, "Al": 31.0, "Fe": 7.4, "Si": 32.4,
    "Mg": 25.2, "Na": 9.0, "K": 6.5, "Ca": 15.0, "S": 9.3,
    "P": 24.0, "Zn": 5.0, "Cu": 2.5, "Ag": 0.5, "Au": 0.0,
    "Pt": 0.0, "O": 0.0, "N": 0.0, "Cl": 0.0, "F": 0.0,
    "He": 0.0, "Ne": 0.0, "Ar": 0.0, "Li": 20.0, "Be": 24.0,
    "B": 30.0, "Ti": 10.0, "V": 8.0, "Cr": 6.0, "Mn": 5.0,
    "Co": 3.0, "Ni": 3.0, "Zn": 5.0, "Sn": 3.0, "Pb": 1.0,
    "U": 0.0, "Pu": 0.0
}
SPEED_OF_LIGHT = 299792458
TNT_ENERGY_MJ_PER_KG = 4.184
def calculate_annihilation(mass_kg):
    energy_joules = mass_kg * (SPEED_OF_LIGHT ** 2)
    energy_mj = energy_joules / 1_000_000
    tnt_equivalent = energy_mj / TNT_ENERGY_MJ_PER_KG
    return energy_mj, tnt_equivalent
def calculate_chemical(composition, mass_kg):
    total_energy = 0.0
    for symbol, fraction in composition:
        enthalpy = ENTHALPY_OXIDATION.get(symbol, 0.0)
        total_energy += enthalpy * (fraction / 100) * mass_kg
    tnt_equivalent = total_energy / TNT_ENERGY_MJ_PER_KG
    return total_energy, tnt_equivalent
def calculate_nuclear(composition, mass_kg):
    for symbol, fraction in composition:
        if symbol in ["U", "Pu"] and fraction > 1:
            energy_per_kg = 89_000_000_000
            energy_mj = energy_per_kg * mass_kg * (fraction / 100)
            tnt = energy_mj / TNT_ENERGY_MJ_PER_KG
            return energy_mj, tnt, f"деление ({symbol})"
        if symbol in ["H", "He", "Li"] and fraction > 5:
            energy_per_kg = 630_000_000_000
            energy_mj = energy_per_kg * mass_kg * (fraction / 100)
            tnt = energy_mj / TNT_ENERGY_MJ_PER_KG
            return energy_mj, tnt, f"синтез ({symbol})"
    return 0.0, 0.0, "нет"
def calculate_physical(composition, boiling_point, mass_kg):
    if boiling_point > -273.15 and boiling_point < 5000:
        latent_heat = 2.0 * mass_kg
        gas_volume = mass_kg * 1.7
        tnt = latent_heat / TNT_ENERGY_MJ_PER_KG
        return latent_heat, tnt, gas_volume
    return 0.0, 0.0, 0.0
def calculate_gravitational(mass_kg):
    """
    Гравитационный взрыв (схлопывание).
    Энергия ≈ 10% от массы в энергию (как при отскоке сверхновой).
    """
    energy_joules = 0.1 * mass_kg * (SPEED_OF_LIGHT ** 2)
    energy_mj = energy_joules / 1_000_000
    tnt = energy_mj / TNT_ENERGY_MJ_PER_KG
    return energy_mj, tnt
def calculate_blast_radius(tnt_kg):
    if tnt_kg <= 0:
        return 0.0
    return 3.5 * (tnt_kg ** (1 / 3))
def calculate_rating(energy_mj, speed, gas_volume, complexity, danger):
    max_energy = 89_875_517_873_681
    norm_energy = min(energy_mj / max_energy, 1.0)

    speed_values = {"мгновенно": 1.0, "быстро": 0.7, "медленно": 0.3}
    norm_speed = speed_values.get(speed, 0.5)

    norm_gas = min(gas_volume / 1000, 1.0) if gas_volume else 0.0
    norm_complexity = max(0.0, 1.0 - (complexity / 10))
    norm_danger = max(0.0, 1.0 - (danger / 10))

    rating = (norm_energy * 35) + (norm_speed * 15) + (norm_gas * 15) + (norm_complexity * 20) + (norm_danger * 15)
    return int(round(rating))
def generate_recipes(substance_name, mass_kg, substance_data):
    recipes = []
    composition = substance_data["composition"]
    boiling_point = substance_data.get("boiling_point", 0.0)
    energy, tnt = calculate_chemical(composition, mass_kg)
    if energy > 0.01:
        radius = calculate_blast_radius(tnt)
        rating = calculate_rating(energy, "быстро", 0.0, 5, 5)
        recipes.append({
            "method": "Химический",
            "energy_mj": energy,
            "tnt_equivalent": tnt,
            "blast_radius": radius,
            "rating": rating,
            "warning": "Требуется окислитель (кислород/фтор)."
        })
    energy, tnt, nuc_type = calculate_nuclear(composition, mass_kg)
    if energy > 0:
        radius = calculate_blast_radius(tnt)
        rating = calculate_rating(energy, "мгновенно", 0.0, 10, 9)
        recipes.append({
            "method": f"Ядерный ({nuc_type})",
            "energy_mj": energy,
            "tnt_equivalent": tnt,
            "blast_radius": radius,
            "rating": rating,
            "warning": "Требуется коллайдер или нейтронный источник!"
        })
    energy, tnt, gas_vol = calculate_physical(composition, boiling_point, mass_kg)
    if energy > 0.01:
        radius = calculate_blast_radius(tnt)
        rating = calculate_rating(energy, "медленно", gas_vol, 3, 3)
        recipes.append({
            "method": "Физический",
            "energy_mj": energy,
            "tnt_equivalent": tnt,
            "blast_radius": radius,
            "gas_volume": gas_vol,
            "rating": rating,
            "warning": "Резкий нагрев в герметичной ёмкости."
        })
    energy, tnt = calculate_gravitational(mass_kg)
    radius = calculate_blast_radius(tnt)
    rating = calculate_rating(energy, "мгновенно", 0.0, 10, 10)
    recipes.append({
        "method": "Гравитационный (схлопывание)",
        "energy_mj": energy,
        "tnt_equivalent": tnt,
        "blast_radius": radius,
        "rating": rating,
        "warning": "Требуется давление нейтронной звезды!"
    })
    energy, tnt = calculate_annihilation(mass_kg)
    radius = calculate_blast_radius(tnt)
    rating = calculate_rating(energy, "мгновенно", 0.0, 10, 10)
    recipes.append({
        "method": "Аннигиляция",
        "energy_mj": energy,
        "tnt_equivalent": tnt,
        "blast_radius": radius,
        "rating": rating,
        "warning": "Требуется антивещество! Невозможно хранить!"
    })
    recipes.sort(key=lambda x: x["rating"], reverse=True)
    return recipes
def print_recipes(recipes, substance_name, mass_kg):
    print(f"\n{'=' * 70}")
    print(f" ВЗРЫВ ДЛЯ: {substance_name.upper()} (масса: {mass_kg} кг)")
    print(f"{'=' * 70}\n")

    if not recipes:
        print(" Нет доступных способов взрыва для этого вещества.")
        return

    for i, rec in enumerate(recipes, 1):
        stars = "★" * min(rec["rating"] // 10 + 1, 10)
        print(f"{i}. {rec['method'].upper()} (рейтинг: {rec['rating']}) {stars}")
        print(f"    Энергия: {rec['energy_mj']:.2e} МДж")
        print(f"    ТНТ-эквивалент: {rec['tnt_equivalent']:.2e} кг")
        print(f"    Радиус поражения: {rec['blast_radius']:.2f} м")
        if "gas_volume" in rec:
            print(f"    Объём газа: {rec['gas_volume']:.2f} м³")
        print(f"    {rec['warning']}")
        print()
def main():
    print(" ПРОГРАММА ВЗРЫВА ВСЕГО v4.0 (Python)")
    print("=" * 50)

    # Загружаем таблицу
    periodic_table = load_elements("elements.json")
    print(f" Загружено элементов: {len(periodic_table)}")
    print(f" Доступно веществ: {len(SUBSTANCES_DB)}")
    print()
    substance_name = input(" Что взрываем? > ").strip().lower()
    if substance_name not in SUBSTANCES_DB:
        print(f"⚠ Вещество '{substance_name}' не найдено.")
        print("Добавьте его вручную в SUBSTANCES_DB или выберите из списка.")
        return
    mass_str = input(" Введите массу в кг > ")
    try:
        mass_kg = float(mass_str)
    except ValueError:
        print(" Ошибка: масса должна быть числом.")
        return
    if mass_kg <= 0:
        print(" Ошибка: масса должна быть положительной.")
        return
    substance_data = SUBSTANCES_DB[substance_name]
    recipes = generate_recipes(substance_name, mass_kg, substance_data)
    print_recipes(recipes, substance_name, mass_kg)
if __name__ == "__main__":
    main()