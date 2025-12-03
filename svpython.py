import turtle

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")

# Turtle setup
t = turtle.Turtle()
t.speed(0)
t.width(3)

# Function to convert HSV → RGB (Turtle supports RGB 0–1)
def hsv_to_rgb(h, s, v):
    import colorsys
    return colorsys.hsv_to_rgb(h, s, v)

# Draw rotating gradient squares
for i in range(60):
    r, g, b = hsv_to_rgb(i / 60, 1, 1)   # smooth gradient through rainbow
    t.color(r, g, b)

    for _ in range(4):   # draw square
        t.forward(120)
        t.right(90)

    t.right(6)  # rotate slightly

turtle.done()
