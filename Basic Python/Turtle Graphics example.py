# Create the first python game where you control an moving object until it hits the target.

import turtle
import random

def turn_left():
    arrow.left(22.5)


def turn_right():
    arrow.right(22.5)


def you_win():
    end_title.color("Green")
    end_title.goto(-230, 0)
    end_title.showturtle()
    end_title.write("YOU WON!!", font=("arial", 60, "bold"))


def you_lost():
    end_title.color("red")
    end_title.goto(-230, 0)
    end_title.showturtle()
    end_title.write("YOU LOST!!", font=("arial", 60, "bold"))


end_title = turtle.Turtle()
end_title.hideturtle()
end_title.penup()
end_title.shapesize(0.1)


screen = turtle.Screen()

screen.bgcolor("black")
screen.listen()
screen.onkeypress(turn_left, "Left")
screen.onkeypress(turn_right, "Right")


ball = turtle.Turtle()
random_x = random.randint(-340, 340)
random_y = random.randint(-290, 290)
ball_radius = 20

ball.penup()
ball.hideturtle()
ball.goto(random_x, random_y)
ball.dot(ball_radius * 2, "blue")


arrow = turtle.Turtle()

arrow.shape("arrow")
arrow.color("yellow")
arrow.pensize(2)
arrow.shapesize(1)


while True:
    arrow.forward(1.5)
    if arrow.distance(ball) < ball_radius:
        you_win()
        break
    elif arrow.xcor() > 350 or arrow.xcor() < -360 or arrow.ycor() > 300 or arrow.ycor() < -290:
        you_lost()
        break

turtle.done()