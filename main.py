import turtle
turtle.Screen().bgcolor("Red")
sc = turtle.Screen()
sc.setup(600, 300)
turtle.title("Welcome to Turtle Window")
board = turtle.Turtle()
for i in range(4):
    board.forward(100)
    board.left(90)
    i = i+1