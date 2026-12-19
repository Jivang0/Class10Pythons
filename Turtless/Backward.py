# import turtle  
# sk = turtle.Turtle() 
# sk.backward(50) 
# turtle.mainloop()

# import turtle  
# t = turtle.Turtle()  
# t.heading()  # heading() means where turtle if facing , direction of turtle
# t.left(90)  
# t.heading()  
# turtle.mainloop()  

# penup()
# import turtle
# turtle.color("red")
# turtle.hideturtle() # hiding the turtle
# turtle.speed(1) # speed of drawing 1
# turtle.left(90)
# for i in range(4):
#     turtle.forward(30)
#     turtle.penup()
#     turtle.forward(30)    
#     turtle.pendown()
# turtle.exitonclick()


# Color()
# import turtle
# turtle.forward(50)
#  # change the color of turtle
# turtle.color("blue")
# turtle.forward(150)
# turtle.color("red")
# turtle.forward(150)
# turtle.done()


import turtle  
# for default shape 
turtle.speed(3)
turtle.begin_fill()
turtle.color("yellow")
turtle.forward(100) 
# for circle shape 
turtle.shape("circle") 
turtle.right(60) 
turtle.forward(100) 
# for triangle shape 
turtle.shape("triangle") 
turtle.right(60) 
turtle.forward(100) 
# for square shape 
turtle.shape("square") 
turtle.right(60) 
turtle.forward(100) 
# for arrow shape 
turtle.shape("arrow") 
turtle.right(60) 
turtle.forward(100) 
# for turtle shape 
turtle.shape("turtle") 
turtle.right(60) 
turtle.forward(100)
turtle.end_fill()
turtle.hideturtle()
turtle.done()


# import turtle 
# t = turtle.Turtle()
# r = int(input("Enter the radius of the circle:"))
# col= input("Enter the color name or hex value of color(#RRGGBB):")
# t.fillcolor(col)
# t.begin_fill()
# t.circle(r)
# t.end_fill()
