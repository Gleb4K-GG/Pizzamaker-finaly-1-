import hashlib
import json
import os

os.makedirs("json", exist_ok=True)

CONFIG_PATH = "json/config.json"
DATA_PATH = "json/data.json"

DEFAULT_DATA = {
    "tables": [True] * 26,
    "robot": {
        "available_toppings": [
            "пепперони",
            "грибы",
            "бекон",
            "оливки",
            "сыр чедр",
            "сыр блючиз",
            "солёные огурцы",
        ],
        "current_toppings": [],
        "inventory": {
            "тесто": 50,
            "соус": 50,
            "сыр": 40,
            "пепперони": 15,
            "грибы": 15,
            "бекон": 15,
            "оливки": 15,
            "сыр чедр": 15,
            "сыр блючиз": 15,
            "солёные огурцы": 15,
            "Картошка фри": 20,
            "Сырные палочки": 20,
            "Рисовые шарики с лососем во фритюре": 20,
            "Картошка по-деревенски": 20,
            "Мохито (безалкогольный)": 20,
            "Мохито": 20,
            "Кока-кола": 30,
            "Фанта": 30,
            "Спрайт": 30,
            "Обычная вода": 30,
            "Газированная вода": 30,
            "Капучино": 25,
            "Американо": 25,
            "Раф": 25,
            "Латте": 25,
        },
    },
    "menu": {
        "Еда": {
            "Пицца 4 сыра": {
                "детская (маленькая)": "320 руб.",
                "взрослая (средняя)": "550 руб.",
                "взрослая (большая)": "720 руб.",
                "для маленькой компании (сет из 2-х пицц)": "990 руб.",
                "для большой компании (мега-размер 50 см)": "1350 руб.",
            },
            "Пицца Пеперони": {
                "детская (маленькая)": "350 руб.",
                "взрослая (средняя)": "590 руб.",
                "взрослая (большая)": "790 руб.",
                "для маленькой компании (сет из 2-х пицц)": "1050 руб.",
                "для большой компании (мега-размер 50 см)": "1450 руб.",
            },
            "Мясная пицца": {
                "детская (маленькая)": "380 руб.",
                "взрослая (средняя)": "640 руб.",
                "взрослая (большая)": "850 руб.",
                "для маленькой компании (сет из 2-х пицц)": "1150 руб.",
                "для большой компании (мега-размер 50 см)": "1550 руб.",
            },
            "Пицца с беконом": {
                "детская (маленькая)": "360 руб.",
                "взрослая (средняя)": "610 руб.",
                "взрослая (большая)": "820 руб.",
                "для маленькой компании (сет из 2-х пицц)": "1100 руб.",
                "для большой компании (мега-размер 50 см)": "1500 руб.",
            },
            "Пицца Римская": {
                "детская (маленькая)": "390 руб.",
                "взрослая (средняя)": "660 руб.",
                "взрослая (большая)": "890 руб.",
                "для маленькой компании (сет из 2-х пицц)": "1200 руб.",
                "для большой компании (мега-размер 50 см)": "1600 руб.",
            },
            "Картошка фри": {
                "детская (маленькая)": "120 руб.",
                "взрослая (средняя)": "180 руб.",
                "взрослая (большая)": "240 руб.",
                "для маленькой компании (XL порция)": "310 руб.",
                "для большой компании (Party Box)": "480 руб.",
            },
            "Сырные палочки": {
                "детская (маленькая)": "150 руб.",
                "взрослая (средняя)": "220 руб.",
                "взрослая (большая)": "290 руб.",
                "для маленькой компании (сет 12 шт.)": "420 руб.",
                "для большой компании (Party Box 24 шт.)": "750 руб.",
            },
            "Рисовые шарики с лососем во фритюре": {
                "детская (маленькая)": "190 руб.",
                "взрослая (средняя)": "280 руб.",
                "взрослая (большая)": "380 руб.",
                "для маленькой компании (сет 10 шт.)": "520 руб.",
                "для большой компании (Party Box 20 шт.)": "950 руб.",
            },
            "Картошка по-деревенски": {
                "детская (маленькая)": "130 руб.",
                "взрослая (средняя)": "190 руб.",
                "взрослая (большая)": "250 руб.",
                "для маленькой компании (XL порция)": "330 руб.",
                "для большой компании (Party Box)": "500 руб.",
            },
        },
        "Сеты для компаний (Взрослые)": {
            "Сет 'Парочка Голубей' (на 2-4 чел.)": {
                "состав": "Пицца Римская (средняя), Картошка фри (XL порция), 2 Кока-колы",
                "цена": "1050 руб.",
                "расход": {"тесто": 1, "соус": 1, "сыр": 1, "Картошка фри": 1, "Кока-кола": 2},
            },
            "Сет 'Мясной Перекус' (на 2-4 чел.)": {
                "состав": "Мясная пицца (средняя), Рисовые шарики с лососем (сет 10 шт.)",
                "цена": "1020 руб.",
                "расход": {"тесто": 1, "соус": 1, "сыр": 1, "Рисовые шарики с лососем во фритюре": 1},
            },
            "Мега-Сет 'Стая Голубей' (на 6-10 чел.)": {
                "состав": "3 Большие пиццы (Пеперони, Мясная, С беконом), 2 Party Box (Фри и Деревенская), 2л Спрайта",
                "цена": "3800 руб.",
                "расход": {
                    "тесто": 3,
                    "соус": 3,
                    "сыр": 3,
                    "Картошка фри": 1,
                    "Картошка по-деревенски": 1,
                    "Спрайт": 2,
                },
            },
            "Сет 'Римские Каникулы' (на 6-10 чел.)": {
                "состав": "2 Мега-пиццы 50см (Римская и 4 сыра), Party Box Сырных палочек (24 шт.), 4 Латте",
                "цена": "3900 руб.",
                "расход": {"тесто": 2, "соус": 2, "сыр": 2, "Сырные палочки": 1, "Латте": 4},
            },
        },
        "Напитки": {
            "Детские (Без кофеина)": [
                {"название": "Мохито (безалкогольный)", "цена": "180 руб."},
                {"название": "Кока-кола", "цена": "120 руб."},
                {"название": "Фанта", "цена": "120 руб."},
                {"название": "Спрайт", "цена": "120 руб."},
                {"название": "Обычная вода", "цена": "80 руб."},
                {"название": "Газированная вода", "цена": "90 руб."},
            ],
            "Взрослые (Содержат кофеин)": [
                {"название": "Капучино", "цена": "160 руб."},
                {"название": "Американо", "цена": "130 руб."},
                {"название": "Раф", "цена": "220 руб."},
                {"название": "Латте", "цена": "180 руб."},
            ],
            "Прохладительные напитки": [
                {"название": "Мохито", "цена": "180 руб."},
                {"название": "Кока-кола", "цена": "120 руб."},
                {"название": "Фанта", "цена": "120 руб."},
                {"название": "Спрайт", "цена": "120 руб."},
                {"название": "Обычная вода", "цена": "80 руб."},
                {"название": "Газированная вода", "цена": "90 руб."},
            ],
        },
    },
}


def init_storage() -> None:
    if not os.path.exists(CONFIG_PATH):
        password = "ZAQ!234567890plm"
        hashed_password = hashlib.sha256(password.encode("utf-8")).hexdigest()
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump({"admin_password": hashed_password}, f, indent=4)

    if not os.path.exists(DATA_PATH):
        with open(DATA_PATH, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_DATA, f, ensure_ascii=False, indent=4)


def load_data() -> dict:
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data: dict) -> None:
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def verify_admin_password(entered_pass: str) -> tuple[bool, str]:
    entered_hash = hashlib.sha256(entered_pass.encode("utf-8")).hexdigest()
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            saved_data = json.load(f)
        if entered_hash == saved_data.get("admin_password"):
            return True, "Доступ разрешён! Добро пожаловать в панель администратора."
        return False, "Неверный пароль!"
    except FileNotFoundError:
        return False, f"Файл конфигурации {CONFIG_PATH} не найден."
    except json.JSONDecodeError:
        return False, "Ошибка чтения JSON в файле конфигурации."


def extract_price(price_str: str) -> int:
    digits = "".join(ch for ch in price_str if ch.isdigit())
    return int(digits) if digits else 0


def get_free_tables(data: dict) -> list[str]:
    return [str(i) for i, is_free in enumerate(data["tables"]) if i >= 1 and is_free]


def get_occupied_tables(data: dict) -> list[str]:
    return [str(i) for i, is_free in enumerate(data["tables"]) if i >= 1 and not is_free]


def book_table(number: int) -> tuple[bool, str]:
    data = load_data()
    if 1 <= number <= 25:
        if data["tables"][number]:
            data["tables"][number] = False
            save_data(data)
            return True, f"Столик №{number} успешно занят!\nВаш заказ принят. Ожидайте заказ в течение 15 минут."
        return False, f"[Ошибка] Столик №{number} уже занят! Выберите другой."
    return False, "[Ошибка] Такого столика нет (доступны номера с 1 по 25)."


def free_all_tables() -> str:
    data = load_data()
    data["tables"] = [True] * 26
    save_data(data)
    return "Все столики успешно освобождены!"


def free_single_table(num: int) -> str:
    data = load_data()
    if not data["tables"][num]:
        data["tables"][num] = True
        save_data(data)
        return f"Столик №{num} теперь свободен."
    return f"Столик №{num} и так был свободен."


def restock_all(amount: int) -> str:
    data = load_data()
    inventory = data["robot"]["inventory"]
    for key in inventory:
        inventory[key] += amount
    save_data(data)
    return f"Все запасы успешно пополнены на +{amount} порц.!"


def restock_selected(item_names: list[str], amount: int) -> list[str]:
    data = load_data()
    inventory = data["robot"]["inventory"]
    updated_logs = []
    for name in item_names:
        inventory[name] += amount
        updated_logs.append(f"• {name}: теперь {inventory[name]} порц.")
    save_data(data)
    return updated_logs


def build_menu_structure(menu: dict, category: str) -> tuple[list[dict], dict[int, dict]]:
    idx = 1
    indexed_items = {}
    sections = []

    rules = {
        "с детьми": {
            "food_groups": ["детская", "взрослая"],
            "show_sets": False,
            "drink_groups": ["детские", "взрослые"],
        },
        "без детей": {
            "food_groups": ["взрослая"],
            "show_sets": False,
            "drink_groups": ["взрослая", "прохладительные"],
        },
        "с компанией": {
            "food_groups": ["взрослая", "компании"],
            "show_sets": True,
            "drink_groups": ["взрослая", "прохладительные"],
        },
    }
    cfg = rules.get(category, rules["с детьми"])

    food_groups_titles = {
        "детская": "▸ Детская еда",
        "взрослая": "▸ Взрослая еда",
        "компании": "▸ Еда для компаний",
    }

    food_groups = []
    for group_key in cfg["food_groups"]:
        dishes_list = []
        for dish, sizes in menu["Еда"].items():
            matched = {k: v for k, v in sizes.items() if group_key in k.lower()}
            if not matched:
                continue

            is_pizza = "пицц" in dish.lower()
            size_entries = []
            for size, price in matched.items():
                if is_pizza:
                    pizzas_needed = 2 if "маленькой компании" in size.lower() else 1
                    ingredients = {"тесто": pizzas_needed, "соус": pizzas_needed, "сыр": pizzas_needed}
                else:
                    pizzas_needed = 0
                    ingredients = {dish: 1}

                indexed_items[idx] = {
                    "name": f"{dish} ({size})",
                    "price": extract_price(price),
                    "pizzas_count": pizzas_needed,
                    "ingredients": ingredients,
                }
                size_entries.append({"idx": idx, "size": size, "price": price})
                idx += 1

            dishes_list.append({"dish": dish, "sizes": size_entries})
        food_groups.append({"title": food_groups_titles[group_key], "dishes": dishes_list})

    sets_list = []
    if cfg["show_sets"] and "Сеты для компаний (Взрослые)" in menu:
        for set_name, info in menu["Сеты для компаний (Взрослые)"].items():
            ingredients = info.get("расход", {})
            pizzas_in_set = ingredients.get("тесто", 0)
            indexed_items[idx] = {
                "name": set_name,
                "price": extract_price(info["цена"]),
                "pizzas_count": pizzas_in_set,
                "ingredients": ingredients,
            }
            sets_list.append({
                "idx": idx,
                "name": set_name,
                "price": info["цена"],
                "composition": info["состав"],
            })
            idx += 1

    drink_groups = []
    for sub_name, drinks in menu["Напитки"].items():
        if not any(g in sub_name.lower() for g in cfg["drink_groups"]):
            continue
        drinks_entries = []
        for drink in drinks:
            indexed_items[idx] = {
                "name": drink["название"],
                "price": extract_price(drink["цена"]),
                "pizzas_count": 0,
                "ingredients": {drink["название"]: 1},
            }
            drinks_entries.append({"idx": idx, "name": drink["название"], "price": drink["цена"]})
            idx += 1
        drink_groups.append({"title": f"▸ {sub_name}", "drinks": drinks_entries})

    sections.append({"food_groups": food_groups, "sets": sets_list, "drink_groups": drink_groups})
    return sections, indexed_items


def calculate_ingredients(chosen: list[dict]) -> dict[str, int]:
    needed: dict[str, int] = {}
    for item in chosen:
        for ing_name, qty in item["ingredients"].items():
            needed[ing_name] = needed.get(ing_name, 0) + qty
    return needed


def check_missing_ingredients(needed: dict[str, int], inventory: dict[str, int]) -> list[str]:
    return [
        f"{name} (нужно {qty}, осталось {inventory.get(name, 0)})"
        for name, qty in needed.items()
        if inventory.get(name, 0) < qty
    ]


def deduct_ingredients(needed_ingredients: dict[str, int]) -> None:
    data = load_data()
    for ing_name, qty in needed_ingredients.items():
        if ing_name in data["robot"]["inventory"]:
            data["robot"]["inventory"][ing_name] -= qty
    save_data(data)
