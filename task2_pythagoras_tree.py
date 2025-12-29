import turtle


def draw_pythagoras_tree(t, length, level):
    if level == 0:
        return

    t.forward(length)
    t.left(45)
    draw_pythagoras_tree(t, length * 0.7, level - 1)
    t.right(45)
    t.right(45)
    draw_pythagoras_tree(t, length * 0.7, level - 1)

    t.left(45)
    t.backward(length)


def main():
    level = int(input("Введіть рівень рекурсії (5–9): "))

    screen = turtle.Screen()
    screen.setup(width=900, height=800)
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.color("brown")
    t.speed(0)
    t.hideturtle()
    t.left(90)

    t.penup()
    t.goto(0, -350)
    t.pendown()

    draw_pythagoras_tree(t, 140, level)

    screen.mainloop()


if __name__ == "__main__":
    main()
