import turtle
s = turtle.Turtle()
s.speed(3)
wn = turtle.Screen()
wn.bgcolor("black")
s.begin_fill()
s.fill_color("red")
for i in range(4):
    s.forward(90)
    s.right(90)
s.end_fill()
s.hideturtle()
turtle.done()
