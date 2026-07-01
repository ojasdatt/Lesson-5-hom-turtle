import turtle
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Color loop illusion")

t = turtle.Turtle()
t.speed(0)

colors = ["Red","Orange", "Yellow", "green", "purple", "Blue", "White"]

for i in range(125):
    t.pencolor(colors[i % len(colors)])
    t.forward(i *3)
    t.right(59)

turtle.done()