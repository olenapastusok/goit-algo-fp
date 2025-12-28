import random
import matplotlib.pyplot as plt

def simulate_dice_rolls(num_rolls):
    # Теоретичні ймовірності для порівняння
    theoretical_probs = {
        2: 2.78, 3: 5.56, 4: 8.33, 5: 11.11, 6: 13.89, 
        7: 16.67, 8: 13.89, 9: 11.11, 10: 8.33, 11: 5.56, 12: 2.78
    }
    
    # Словник для підрахунку результатів
    results = {i: 0 for i in range(2, 13)}

    # Симуляція кидків
    for _ in range(num_rolls):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        results[die1 + die2] += 1

    # Обчислення відсоткової ймовірності
    monte_carlo_probs = {sum_val: (count / num_rolls) * 100 for sum_val, count in results.items()}

    # Вивід таблиці в консоль
    print(f"{'Сума':<10} | {'Монте-Карло (%)':<18} | {'Теорія (%)':<12} | {'Різниця'}")
    print("-" * 60)
    for s in range(2, 13):
        diff = abs(monte_carlo_probs[s] - theoretical_probs[s])
        print(f"{s:<10} | {monte_carlo_probs[s]:<18.2f} | {theoretical_probs[s]:<12.2f} | {diff:.2f}")

    return theoretical_probs, monte_carlo_probs

# Налаштування
num_rolls = 100000  # Кількість кидків
theory, simulation = simulate_dice_rolls(num_rolls)

# Побудова графіка
sums = list(simulation.keys())
plt.figure(figsize=(10, 6))
plt.bar(sums, list(simulation.values()), alpha=0.6, label='Метод Монте-Карло', color='skyblue')
plt.plot(sums, list(theory.values()), color='red', marker='o', linestyle='dashed', label='Теоретичні дані')

plt.xlabel('Сума чисел на кубиках')
plt.ylabel('Ймовірність (%)')
plt.title(f'Ймовірності сум при {num_rolls} кидках')
plt.xticks(range(2, 13))
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()