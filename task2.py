import turtle


def koch_segment(t: turtle.Turtle, length: float, level: int) -> None:
    if level == 0:
        t.forward(length)
    else:
        length /= 3.0
        koch_segment(t, length, level - 1)
        t.left(60)
        koch_segment(t, length, level - 1)
        t.right(120)
        koch_segment(t, length, level - 1)
        t.left(60)
        koch_segment(t, length, level - 1)


def koch_snowflake(level: int, side: float = 300.0) -> None:
    screen = turtle.Screen()
    screen.title(f"Сніжинка Коха, рівень {level}")

    t = turtle.Turtle()
    t.speed("fastest")
    t.penup()
    t.goto(-side / 2, side / 3)
    t.pendown()

    for _ in range(3):
        koch_segment(t, side, level)
        t.right(120)

    t.hideturtle()
    screen.mainloop()


def main():
    try:
        level = int(input("Введіть рівень рекурсії (наприклад, 0–5): "))
    except ValueError:
        print("Потрібно ввести ціле число.")
        return

    if level < 0:
        print("Рівень рекурсії має бути невід’ємним.")
        return

    koch_snowflake(level)


if __name__ == "__main__":
    main()
