import turtle
t = turtle.Turtle()
list = ['red','yellow','green','orange','blue','black','pink']
for i in range(10):
    t.color(list[i%5])
    t.pensize(i/11)
    t.forward(i)
    t.left(60)


import turtle

t = turtle.Turtle()
t.speed(3)

# Red fill with blue border
t.color("blue", "red")
t.pensize(5)

t.begin_fill()

# Start from bottom-left
t.left(90)
t.forward(300)

# Upper triangle
t.right(90)
t.forward(180)
t.goto(0, 150)

# Lower triangle
t.goto(220, 150)
t.goto(0, 0)

t.end_fill()

t.hideturtle()
turtle.done()
