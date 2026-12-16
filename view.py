def show_message(text: str) -> None:
    print(text)


def ask_input(prompt: str) -> str:
    return input(prompt)


def show_inventory(inventory: dict[str, int]) -> dict[int, str]:
    print("\n--- Склад ингредиентов и продуктов ---")
    indexed_inv = {}
    for idx, (item_name, count) in enumerate(inventory.items(), start=1):
        print(f"  {idx}. {item_name}: {count} порц.")
        indexed_inv[idx] = item_name
    print("--------------------------------------\n")
    return indexed_inv


def show_admin_menu() -> str:
    print(
        "\n1 — Показать статус запасов"
        "\n2 — Пополнить ингредиенты (выборочно или все)"
        "\n3 — Освободить столики"
        "\n0 — Выход"
    )
    return input("Выберите действие: ").strip()


def show_menu(sections: list[dict]) -> None:
    data = sections[0]
    print(f"\n{'=' * 42}\n                 ЕДА И СЕТЫ\n{'=' * 42}")

    for group in data["food_groups"]:
        print(f"\n{group['title']}")
        for dish_entry in group["dishes"]:
            print(f"  {dish_entry['dish']}:")
            for s in dish_entry["sizes"]:
                print(f"    {s['idx']}. {s['size']} — {s['price']}")

    if data["sets"]:
        print("\n▸ Сеты для компаний")
        for s in data["sets"]:
            print(f"    {s['idx']}. {s['name']} — {s['price']}")
            print(f"       Состав: {s['composition']}")

    print(f"\n{'=' * 42}\n                  НАПИТКИ\n{'=' * 42}")
    for d_group in data["drink_groups"]:
        print(f"\n{d_group['title']}")
        for d in d_group["drinks"]:
            print(f"    {d['idx']}. {d['name']} — {d['price']}")
    print()


def show_missing_ingredients(missing: list[str]) -> None:
    print("[Ошибка] На складе не хватает продуктов для этого заказа:")
    for m in missing:
        print(f"  • {m}")
    print("Выберите другие позиции или обратитесь к администратору для пополнения запасов.")


def show_receipt(chosen: list[dict], chosen_toppings: list[str], total_price: int) -> None:
    print("\n--- Ваш чек ---")
    for item in chosen:
        print(f"• {item['name']} — {item['price']} руб.")
    if chosen_toppings:
        print(f"• Топпинги к пицце: {', '.join(chosen_toppings)}")
    print(f"Итого к оплате: {total_price} руб.")


def show_cooking_status(total_pizzas: int, chosen_toppings: list[str]) -> None:
    if total_pizzas > 0:
        print("Отправляем пиццу в печь...")
        toppings_str = ", ".join(chosen_toppings) if chosen_toppings else "без топпингов"
        print(f"Готово! Ваша пицца ({toppings_str}) испечена.\n")
