# import turtle

# # Create turtle
# t = turtle.Turtle()
# t.speed(3)

# # Set pen color using hex value
# t.color("#0000FF")   # Blue

# # Set fill color using hex value
# t.fillcolor("#FFFF00")  # Yellow

# # Start filling
# t.begin_fill()

# # Draw a square
# for i in range(4):
#     t.forward(150)
#     t.right(90)

# # Stop filling
# t.end_fill()

# turtle.done()


import turtle
t = turtle.Turtle()
t.speed(3)
# Take colors from the user
pen_color = input("Enter pen color in hex (e.g. #0000FF): ") # Outside the filling
fill_color = input("Enter fill color in hex (e.g. #FFFF00): ") # Inside the filling
# Set pen and fill colors
t.pencolor(pen_color)
t.fillcolor(fill_color)
# Start filling
t.begin_fill()
# Draw a square
for i in range(4):
    t.forward(150)
    t.right(90)
t.end_fill()
turtle.done()