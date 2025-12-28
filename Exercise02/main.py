import turtle
import math

# Кут розгалуження. Візьмемо класичне дерево Піфагора - 45 градусів.
BRANCH_ANGLE = 45
# Коефіцієнт зменшення довжини гілки: 1 / sqrt(2) ≈ 0.707
SCALE_FACTOR = 0.7
# Мінімальна довжина гілки, після якої рекурсія зупиняється
MIN_LENGTH = 2

def draw_pythagoras_tree(t, branch_length, level, max_level):
    """
    Рекурсивна функція для малювання дерева Піфагора.

    Аргументи:
    t -- об'єкт черепашки (turtle)
    branch_length -- довжина поточної гілки
    level -- поточний рівень рекурсії (зменшується до 0)
    max_level -- початковий максимальний рівень (для розрахунку кольору)
    """

    if level == 0 or branch_length < MIN_LENGTH:
        return

    pensize = max(1, branch_length // 10)
    t.pensize(pensize)

    if level > max_level * 0.6:
        t.pencolor("saddle brown")  # Старі гілки
    else:
        green_intensity = int(255 * (1 - level / max_level))
        green_intensity = max(0, min(255, green_intensity)) 
        t.pencolor((0, green_intensity, 50))

    # --- Малювання стовбура ---
    t.forward(branch_length)

    # --- Рекурсивний крок ---
    
    # Підготовка до лівої гілки
    t.left(BRANCH_ANGLE)
    
    # Рекурсивний виклик для лівої гілки:
    draw_pythagoras_tree(t, branch_length * SCALE_FACTOR, level - 1, max_level)

    # Підготовка до правої гілки
    # Ми були повернуті наліво на BRANCH_ANGLE. Щоб повернути направо
    # відносно стовбура, треба повернути назад на 2 * BRANCH_ANGLE.
    t.right(BRANCH_ANGLE * 2)

    # Рекурсивний виклик для правої гілки
    draw_pythagoras_tree(t, branch_length * SCALE_FACTOR, level - 1, max_level)
    
    # Повертаємо кут назад (компенсуємо поворот направо)
    t.left(BRANCH_ANGLE)
    
    t.penup()
    t.backward(branch_length)
    t.pendown()

def setup_turtle_environment():
    """Налаштовує екран та черепашку для малювання."""
    screen = turtle.Screen()
    screen.title("Фрактал 'Дерево Піфагора'")
    screen.colormode(255)
    screen.bgcolor("black")

    t = turtle.Turtle()
    t.shape("turtle")
    t.speed("fastest")
    
    t.left(90)  
    t.penup()
    t.goto(0, -250) 
    t.pendown()
    
    return t, screen

def main():
    try:
        recursion_level = int(input("Введіть бажаний рівень рекурсії (рекомендовано 8-12): "))
        if recursion_level < 0:
            print("Рівень не може бути від'ємним. Встановлено 0.")
            recursion_level = 0
        elif recursion_level > 15:
             print("Увага: Високий рівень рекурсії може зайняти багато часу!")
    except ValueError:
        print("Некоректне введення. Використано значення за замовчуванням: 8")
        recursion_level = 8


    my_turtle, my_screen = setup_turtle_environment()
    
    # Початкова довжина стовбура
    initial_length = 150 
    
    print(f"Починаю малювання дерева рівня {recursion_level}...")
    draw_pythagoras_tree(my_turtle, initial_length, recursion_level, recursion_level)
    my_turtle.hideturtle()
    print("Малювання завершено. Клікніть на вікно, щоб закрити.")
    my_screen.exitonclick()

if __name__ == "__main__":
    main()