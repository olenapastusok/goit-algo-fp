def greedy_algorithm(items, budget):
    # Обчислюємо співвідношення калорій до вартості для кожної страви
    # Створюємо список кортежів: (назва, калорійність / вартість, вартість, калорійність)
    ratio_items = []
    for name, info in items.items():
        ratio = info['calories'] / info['cost']
        ratio_items.append((name, ratio, info['cost'], info['calories']))

    # Сортуємо за спаданням співвідношення (ratio)
    ratio_items.sort(key=lambda x: x[1], reverse=True)

    total_calories = 0
    selected_items = []
    remaining_budget = budget

    for name, ratio, cost, calories in ratio_items:
        if remaining_budget >= cost:
            selected_items.append(name)
            total_calories += calories
            remaining_budget -= cost

    return {
        "items": selected_items,
        "total_calories": total_calories,
        "remaining_budget": remaining_budget
    }


def dynamic_programming(items, budget):
    # Перетворюємо словник у списки для зручності індексації
    names = list(items.keys())
    costs = [items[name]['cost'] for name in names]
    calories = [items[name]['calories'] for name in names]
    n = len(names)

    # Створюємо таблицю DP: dp[i][w] — макс. калорійність з перших i елементів при бюджеті w
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    # Заповнюємо таблицю
    for i in range(1, n + 1):
        for w in range(budget + 1):
            if costs[i-1] <= w:
                # Вибираємо максимум: брати страву або не брати
                dp[i][w] = max(calories[i-1] + dp[i-1][w - costs[i-1]], dp[i-1][w])
            else:
                dp[i][w] = dp[i-1][w]

    # Відновлення набору страв
    result_items = []
    w = budget
    for i in range(n, 0, -1):
        # Якщо значення змінилося, значить цей предмет був доданий
        if dp[i][w] != dp[i-1][w]:
            result_items.append(names[i-1])
            w -= costs[i-1]

    return {
        "items": result_items,
        "total_calories": dp[n][budget],
        "remaining_budget": w
    }

# Вхідні дані
items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

budget = 100

# Виконання
print("--- Жадібний алгоритм ---")
print(greedy_algorithm(items, budget))

print("\n--- Динамічне програмування ---")
print(dynamic_programming(items, budget))