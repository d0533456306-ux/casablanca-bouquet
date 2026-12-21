sushi.PY

import turtle
import math
import time

screen = turtle.Screen()
screen.setup(900, 750)
screen.bgcolor("#171b19")
screen.title("Sushi's Casablanca Bouquet")
screen.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

def petal(x, y, angle, size, opening):
    length = size * opening
    width = size * 0.30
    points = []

    for i in range(41):
        u = i / 40
        r = length * u
        w = width * math.sin(math.pi * u)
        points.append((
            x + r*math.cos(angle)-w*math.sin(angle),
            y + r*math.sin(angle)+w*math.cos(angle)
        ))

    for i in range(40, -1, -1):
        u = i / 40
        r = length * u
        w = -width * math.sin(math.pi * u)
        points.append((
            x + r*math.cos(angle)-w*math.sin(angle),
            y + r*math.sin(angle)+w*math.cos(angle)
        ))

    pen.penup()
    pen.goto(points[0])
    pen.pendown()
    pen.color("#e9e3d7", "#fffdf5")
    pen.begin_fill()

    for p in points:
        pen.goto(p)

    pen.end_fill()

flowers = [
    (-190, 120, 65),
    (-80, 220, 75),
    (65, 235, 75),
    (185, 130, 65),
    (-100, 35, 65),
    (100, 40, 65)
]

for frame in range(1, 61):
    pen.clear()
    opening = 0.15 + 0.85 * frame / 60

    for x, y, size in flowers:
        pen.penup()
        pen.goto(x, y)
        pen.pendown()
        pen.color("#52734b")
        pen.pensize(4)
        pen.goto(0, -250)

        for i in range(5):
            angle = math.radians(72*i - 90)
            petal(x, y, angle, size, opening)

        pen.penup()
        pen.goto(x, y)
        pen.dot(12, "#d6b45c")

    screen.update()
    time.sleep(0.05)

screen.mainloop()
