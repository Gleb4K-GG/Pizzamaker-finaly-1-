import model
import view


def handle_show_status() -> dict[int, str]:
    inventory = model.load_data()["robot"]["inventory"]
    return view.show_inventory(inventory)


def handle_restock() -> None:
    indexed_inv = handle_show_status()
    view.show_message("Введите номера позиций через пробел (или 'все' для пополнения всего склада):")
    choice = view.ask_input("Выбор: ").strip().lower()

    if choice == "все":
        try:
            amount = int(view.ask_input("Сколько порций добавить к каждой позиции? "))
            if amount <= 0:
                view.show_message("[Ошибка] Количество должно быть больше 0.")
                return
            msg = model.restock_all(amount)
            view.show_message(msg)
        except ValueError:
            view.show_message("[Ошибка] Введите корректное число.")
        return

    tokens = choice.split()
    invalid = [t for t in tokens if not (t.isdigit() and int(t) in indexed_inv)]
    if not tokens or invalid:
        view.show_message("[Ошибка] Указаны неверные номера позиций.")
        return

    try:
        amount = int(view.ask_input("Сколько порций добавить к выбранным позициям? "))
        if amount <= 0:
            view.show_message("[Ошибка] Количество должно быть больше 0.")
            return
        selected_names = [indexed_inv[int(t)] for t in tokens]
        logs = model.restock_selected(selected_names, amount)
        for line in logs:
            view.show_message(line)
        view.show_message("Запасы успешно обновлены!")
    except ValueError:
        view.show_message("[Ошибка] Введите корректное число.")


def handle_free_tables() -> None:
    data = model.load_data()
    occupied = model.get_occupied_tables(data)
    if not occupied:
        view.show_message("Сейчас все столики свободны.")
        return

    view.show_message(f"Занятые столики: {', '.join(occupied)}")
    cmd = view.ask_input("Введите номер столика для освобождения (или 'все' для очистки всех): ").strip().lower()

    if cmd == "все":
        view.show_message(model.free_all_tables())
    elif cmd.isdigit() and 1 <= int(cmd) <= 25:
        view.show_message(model.free_single_table(int(cmd)))
    else:
        view.show_message("[Ошибка] Неверный ввод.")


def run_admin_panel() -> None:
    view.show_message("\n=== Панель управления роботом и залом ===")
    while True:
        choice = view.show_admin_menu()

        if choice == "1":
            handle_show_status()
        elif choice == "2":
            handle_restock()
        elif choice == "3":
            handle_free_tables()
        elif choice == "0":
            view.show_message("Выход из панели администратора.")
            break
        else:
            view.show_message("[Ошибка] Неизвестная команда.")


def handle_guest_flow() -> None:
    data = model.load_data()
    free_tables = model.get_free_tables(data)
    if not free_tables:
        view.show_message("К сожалению, сейчас все 25 столиков заняты. Пожалуйста, подойдите позже.")
        return

    while True:
        category = view.ask_input("Выберите категорию (с детьми / без детей / с компанией): ").strip().lower()
        if category in ("с детьми", "без детей", "с компанией"):
            break
        view.show_message("[Ошибка] Неверный выбор категории. Попробуйте ещё раз.")

    sections, items = model.build_menu_structure(data["menu"], category)
    view.show_menu(sections)
    inventory = data["robot"]["inventory"]

    while True:
        raw_order = view.ask_input("Введите номера позиций через пробел: ").strip()
        tokens = raw_order.split()
        if not tokens:
            view.show_message("[Ошибка] Вы ничего не ввели. Укажите номера блюд из меню.")
            continue

        invalid = [t for t in tokens if not (t.isdigit() and int(t) in items)]
        if invalid:
            view.show_message(f"[Ошибка] Позиций с номерами ({', '.join(invalid)}) нет в меню. Попробуйте ещё раз.")
            continue

        chosen = [items[int(t)] for t in tokens]
        needed_ingredients = model.calculate_ingredients(chosen)
        missing = model.check_missing_ingredients(needed_ingredients, inventory)

        if missing:
            view.show_missing_ingredients(missing)
            continue
        break

    total_price = sum(item["price"] for item in chosen)
    total_pizzas = sum(item["pizzas_count"] for item in chosen)
    robot = data["robot"]
    chosen_toppings = []

    if total_pizzas > 0:
        available_in_stock = [t for t in robot["available_toppings"] if inventory.get(t, 0) > 0]
        if available_in_stock:
            view.show_message(f"\nДоступные топпинги (бесплатно к пицце): {', '.join(available_in_stock)}")
            while True:
                raw_toppings = view.ask_input(
                    "Введите топпинги через запятую (или Enter без топпингов): "
                ).strip().lower()
                if not raw_toppings:
                    chosen_toppings = []
                    break

                requested = [x.strip() for x in raw_toppings.split(",") if x.strip()]
                invalid_toppings = [t for t in requested if t not in available_in_stock]
                if invalid_toppings:
                    view.show_message(
                        f"[Ошибка] Недоступные топпинги: {', '.join(invalid_toppings)}. Попробуйте заново."
                    )
                    continue

                topping_counts = {t: requested.count(t) for t in set(requested)}
                not_enough_toppings = [t for t, cnt in topping_counts.items() if inventory.get(t, 0) < cnt]
                if not_enough_toppings:
                    view.show_message(f"[Ошибка] Недостаточно на складе: {', '.join(not_enough_toppings)}.")
                    continue

                chosen_toppings = requested
                for t in chosen_toppings:
                    needed_ingredients[t] = needed_ingredients.get(t, 0) + 1
                    view.show_message(f"Добавлен топпинг: {t}")
                break
        else:
            view.show_message("\n[Инфо] Дополнительные топпинги временно закончились.")

    view.show_receipt(chosen, chosen_toppings, total_price)

    while True:
        payment_method = view.ask_input("Чем вы оплачиваете (картой или наличными): ").strip().lower()
        if payment_method == "наличными":
            try:
                cash = float(view.ask_input("Введите сумму оплаты: "))
                if cash >= total_price:
                    view.show_message(f"Оплата принята! Сдача: {cash - total_price:.2f} руб.")
                    break
                else:
                    view.show_message(f"[Ошибка] Недостаточно средств (нужно {total_price} руб.). Попробуйте снова.")
            except ValueError:
                view.show_message("[Ошибка] Введите число. Попробуйте снова.")
        elif payment_method == "картой":
            view.show_message("Оплата картой прошла успешно!")
            break
        else:
            view.show_message("[Ошибка] Неизвестный способ оплаты. Введите 'картой' или 'наличными'.")

    view.show_message("---------------\n")

    model.deduct_ingredients(needed_ingredients)
    view.show_cooking_status(total_pizzas, chosen_toppings)

    view.show_message(f"Свободные столики: {', '.join(free_tables)}")
    while True:
        try:
            table_num = int(view.ask_input("Выберите номер столика (1-25): "))
            success, msg = model.book_table(table_num)
            view.show_message(msg)
            if success:
                break
        except ValueError:
            view.show_message("Введите корректный номер столика (число от 1 до 25).")


def run() -> None:
    model.init_storage()
    while True:
        role = view.ask_input("\nВведите роль (гость / админ / (выход из программы)): ").strip().lower()

        if role in ("выход", "выход из программы"):
            view.show_message("Работа программы завершена.")
            break
        elif role == "гость":
            handle_guest_flow()
        elif role == "админ":
            entered_pass = view.ask_input("Введите пароль администратора: ")
            ok, msg = model.verify_admin_password(entered_pass)
            view.show_message(msg)
            if ok:
                run_admin_panel()
        else:
            view.show_message("Неизвестная роль. Введите 'гость', 'админ' или 'выход'.")
