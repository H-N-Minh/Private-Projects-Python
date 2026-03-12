################################################################################
#                                                                              #
#        ****   ****   ****  *****  *  *  ****  *  *  *****                    #
#        *   *  *   *  *     *   *  * *   *  *  *  *    *                      #
#        ***    ***    ***   *****  *     *  *  *  *    *                      #
#        *   *  *  *   *     *   *  * *   *  *  *  *    *                      #
#        ****   *   *  ****  *   *  *  *  ****  ****    *                      #
#                                                                              #
#  Name: Nhat Minh Hoang                                                       #
#  Matriculation number: 12029170                                              #
#                                                                              #
################################################################################

from turtle import Turtle, Screen, Shape
import random


################################################################################

#                                  PLAY AREA

################################################################################

def draw_play_area():
    play_area.penup()
    play_area.hideturtle()
    play_area.goto(BORDER_LEFT_x_achse, BORDER_BOTTOM_y_achse)
    play_area.pencolor("white")
    play_area.pendown()
    play_area.speed(10)
    for x in range(2):
        play_area.forward(play_area_WIDTH)
        play_area.left(90)
        play_area.forward(play_area_HEIGHT)
        play_area.left(90)
    play_area.hideturtle()


play_area = Turtle()
play_area_WIDTH = 800
play_area_HEIGHT = 600
BORDER_LEFT_x_achse = -(play_area_WIDTH / 2)
BORDER_RIGHT_x_achse = play_area_WIDTH / 2
BORDER_TOP_y_achse = play_area_HEIGHT / 2
BORDER_BOTTOM_y_achse = -(play_area_HEIGHT / 2)


################################################################################

#                                  THE PADDLE

################################################################################

#                               ______________
#                               Drawing paddle
#                               --------------

def draw_paddle():
    paddle.penup()
    # Paddle shape
    paddle_w_half = PADDLE_WIDTH / 2  # 10 units wide
    paddle_h_half = PADDLE_HEIGHT / 2  # 40 units high
    paddle_shape = Shape("compound")
    paddle_points = ((-paddle_h_half, -paddle_w_half),
                     (-paddle_h_half, paddle_w_half),
                     (paddle_h_half, paddle_w_half),
                     (paddle_h_half, -paddle_w_half))
    paddle_shape.addcomponent(paddle_points, "lime")
    screen.register_shape("paddle", paddle_shape)
    paddle.shape("paddle")
    # Move paddles into position
    paddle.setx(BORDER_LEFT_x_achse + 400)
    paddle.sety(BORDER_BOTTOM_y_achse + 20)


def reset_paddle():
    paddle.goto(BORDER_LEFT_x_achse + 400, BORDER_BOTTOM_y_achse + 20)


paddle = Turtle()
PADDLE_WIDTH = 80
PADDLE_HEIGHT = 10


#                               _______________
#                               Paddle movement
#                               ---------------


# Paddle move in direction left/right/stand still:
# ************************************************
def move_left():
    global paddle_move_direction
    paddle_move_direction = -1


def move_right():
    global paddle_move_direction
    paddle_move_direction = 1


def move_stop():
    global paddle_move_direction
    paddle_move_direction = 0


# Moving the paddle one distance per frame
# ****************************************
def update_paddle_positions():
    global stretch_len_counter
    new_x_pos = paddle.xcor() + (paddle_move_direction * paddle_move_speed)
    # Check if paddle stays within play area:
    if stretch_len_counter == 1:  # when paddle size is default
        if (BORDER_LEFT_x_achse + (PADDLE_WIDTH / 2)) <= new_x_pos <= (BORDER_RIGHT_x_achse - (PADDLE_WIDTH / 2)):
            paddle.setx(new_x_pos)
    elif stretch_len_counter == 1.5:  # when paddle size increases 50%
        if (BORDER_LEFT_x_achse + 56) <= new_x_pos <= (BORDER_RIGHT_x_achse - 56):
            paddle.setx(new_x_pos)
    else:  # when paddle size increases another 50%
        if (BORDER_LEFT_x_achse + 85.5) <= new_x_pos <= (BORDER_RIGHT_x_achse - 85.5):
            paddle.setx(new_x_pos)


paddle_move_direction = 0   # =1 is right and =-1 is left
paddle_move_speed = 15  # horizontal movement distance per frame


################################################################################

#                                  THE BOXES

################################################################################

#                               _______________
#                                Drawing Boxes
#                               ---------------

def draw_boxes():
    box = Turtle()
    box.penup()
    box.hideturtle()
    box.speed(10)
    # Box shape
    box_w_half = box_WIDTH / 2  # 10 units wide
    box_h_half = box_HEIGHT / 2  # 40 units high
    box_points = ((-box_h_half, -box_w_half),
                  (-box_h_half, box_w_half),
                  (box_h_half, box_w_half),
                  (box_h_half, -box_w_half))
    screen.register_shape("box", box_points)
    box.shape("box")
    # Move box into position
    box.setx(BORDER_LEFT_x_achse + 55)
    box.sety(BORDER_TOP_y_achse - 30)
    # Clone boxes
    color_counter = 0
    for x in range(number_of_ROWS):
        # Set color
        box.color(str(color_list[color_counter]))
        color_counter += 1
        # print a row
        for each_clone in range(number_of_COLLUMS):
            box.showturtle()
            each_clone = box.clone()
            box_clone_list.append(each_clone)
            box.hideturtle()
            box.forward(86)
        # move to next row
        box.setx(box.xcor() - 86 * number_of_COLLUMS)
        box.sety(box.ycor() - 50)


box_clone_list = []
color_list = ["mediumblue", "turquoise", "orangered"]
number_of_ROWS = 3
number_of_COLLUMS = 9
box_WIDTH = 80
box_HEIGHT = 40


################################################################################

#                                  THE BALL

################################################################################

#                               ______________
#                                Drawing Ball
#                               --------------

def draw_ball():
    ball.penup()
    ball.shape("circle")
    ball.shapesize(BALL_RADIUS / 10, BALL_RADIUS / 10)  # Stretch it to half default size
    ball.color("springgreen")
    ball.sety(BORDER_BOTTOM_y_achse + 40)


def reset_ball():
    global ball_angle_direction
    ball_angle_direction = 0
    ball.setheading(ball_angle_direction)
    ball.goto(0, BORDER_BOTTOM_y_achse + 40)


ball = Turtle()
BALL_RADIUS = 8

#                               _______________
#                                Ball Movement
#                               ---------------
# Ball moves by setting an infinite loop moving motion and control the angle direction of the ball.


def update_ball_position():
    global ball_speed_timer, ball_speed
    if ball_angle_direction == 0:  # when player has not started the game
        ball.setx(paddle.xcor())
    else:  # when game starts
        ball.forward(ball_speed)
        # increase ball speed after certain amount of time/ certain amount of frames.
        if ball_speed < ball_max_speed:
            if ball_speed_timer < 17 * time_between_each_speed_increase:  # the game runs on average 17 frames/second
                ball_speed_timer += 1
            else:
                ball_speed += 1
                ball_speed_timer = 0


def start_ball_random():
    global ball_angle_direction
    if ball_angle_direction == 0:
        ball_angle_direction = random.randint(30, 150)  # set the ball to start flying in random direction
        ball.left(ball_angle_direction)
        game_title.clear()  # hide the "Press SpaceBar to enter"
    else:
        pass


ball_speed_timer = 0  # to count total frames, when this reaches certain frames number then ball speed is increased by 1
ball_angle_direction = 0
ball_speed = 5
ball_max_speed = 20
time_between_each_speed_increase = 15  # "seconds"


#                               ____________________
#                                Collision detection
#                               --------------------


def ball_collides_with_border():  # borders left, right and top.
    global ball_angle_direction
    if ball.xcor() > BORDER_RIGHT_x_achse - BALL_RADIUS*1.5 or ball.xcor() < BORDER_LEFT_x_achse + BALL_RADIUS*1.5:
        ball_angle_direction = ball_angle_direction * (-1) + 180
        ball.setheading(ball_angle_direction)
    if ball.ycor() > BORDER_TOP_y_achse - BALL_RADIUS*2:
        ball_angle_direction *= -1
        ball.setheading(ball_angle_direction)


def ball_collides_with_paddle():
    global ball_angle_direction
    if ball.ycor() < paddle.ycor() + 17:
        if stretch_len_counter == 1 and ball.distance(paddle) < 45:  # when paddle size is default
            ball_angle_direction *= -1
            ball.setheading(ball_angle_direction)
        elif stretch_len_counter == 1.5 and ball.distance(paddle) < 57:  # when paddle size increases 50%
            ball_angle_direction *= -1
            ball.setheading(ball_angle_direction)
        elif stretch_len_counter > 1.5 and ball.distance(paddle) < 90:  # when paddle size increases another 50%:
            ball_angle_direction *= -1
            ball.setheading(ball_angle_direction)


def ball_collides_with_floor():
    if ball.ycor() < BORDER_BOTTOM_y_achse + BALL_RADIUS*2:
        loose_life()
        reset_ball()
        reset_paddle()
        draw_game_title()  # print "Press SpaceBar to start" if lives > 0, else print "YOU LOST"


def ball_collides_with_boxes():
    for i in box_clone_list:
        global ball_angle_direction
        if ball.distance(i) < 45 and ball.ycor() > i.ycor() - 30:  # check if ball hits any box
            i.hideturtle()
            ball_angle_direction *= -1
            ball.setheading(ball_angle_direction)
            box_clone_list.remove(i)  # remove the clone from the clone list
            del i  # remove the clone from the game


################################################################################

#                                 LIVES COUNTER

################################################################################

#                               ______________
#                                Drawing Lives
#                               --------------

def draw_lives():
    global lives
    live_counter.hideturtle()
    live_counter.penup()
    live_counter.goto(-120, BORDER_TOP_y_achse + 20)
    live_counter.color("gold")
    live_counter.write("LIVES: " + str(lives), font=("arial", 45, "bold"))


live_counter = Turtle()

#                               ______________
#                                Lives Counter
#                               --------------


def loose_life():
    global lives, ball_speed, stretch_len_counter
    lives -= 1
    ball_speed = 5  # reset ball speed back to default if ball speed has been increased.
    # increase paddle size by 50% to make game easier
    stretch_len_counter *= 1.5
    paddle.shapesize(stretch_len=stretch_len_counter)
    # update the numbers of lives left
    live_counter.clear()
    live_counter.write("LIVES: " + str(lives), font=("arial", 45, "bold"))


lives = 3
stretch_len_counter = 1  # this represents the size of the paddle: 1 is default, 1.5 is 50% bigger than default, so on..


################################################################################

#                                GAME TITLE

################################################################################

#  There are 3 titles to be used in different situation:
#  1. "Press SpaceBar to start"
#  2. "You Lost!"
#  3. "You Won!"

def draw_game_title():
    game_title.hideturtle()
    game_title.penup()
    game_title.speed(10)
    # ENDGAME Title
    if lives == 0 or len(box_clone_list) == 0:
        # draw background box for endgame titles
        game_title.pensize(2)
        game_title.pencolor("white")
        game_title.fillcolor("lightseagreen")
        game_title.goto(-200, -75)
        game_title.pendown()
        game_title.begin_fill()
        for i in range(2):
            game_title.forward(400)
            game_title.left(90)
            game_title.forward(150)
            game_title.left(90)
        game_title.end_fill()
        game_title.penup()
        game_title.goto(-178, -40)
        # YOU LOST and YOU WON titles
        if lives == 0:
            game_title.color("red")
            game_title.write("YOU LOST!", font=("arial", 50, "bold"))
        else:
            game_title.color("lime")
            game_title.write("YOU WON!", font=("arial", 50, "bold"))
    # Start Game Title
    else:
        game_title.goto(-110, ball.ycor() + 20)
        game_title.color("white")
        game_title.write("Press \"Spacebar\" to start.", font=("arial", 15, "italic"))


game_title = Turtle()


################################################################################

#                                   EXTRAS

################################################################################

def draw_game():
    draw_play_area()
    draw_boxes()
    draw_paddle()
    draw_ball()
    draw_lives()
    draw_game_title()


def user_key_pressed_detection():
    screen.listen()
    screen.onkey(start_ball_random, "space")
    screen.onkeypress(move_left, "a")
    screen.onkeypress(move_left, "Left")
    screen.onkeypress(move_right, "d")
    screen.onkeypress(move_right, "Right")
    screen.onkeyrelease(move_stop, "a")
    screen.onkeyrelease(move_stop, "d")
    screen.onkeyrelease(move_stop, "Left")
    screen.onkeyrelease(move_stop, "Right")


def you_won():
    if len(box_clone_list) == 0:
        reset_ball()
        reset_paddle()
        draw_game_title()  # print YOU WON
        ball.hideturtle()
        paddle.hideturtle()
        return True


################################################################################

#                                GAME LOGIC

################################################################################

#  Main logic (Calling all functions in correct sequence so that the game is playable).

def main():
    draw_game()
    user_key_pressed_detection()
    # Game
    while True:
        ball_collides_with_border()
        ball_collides_with_paddle()
        ball_collides_with_boxes()
        ball_collides_with_floor()  # if True then reset position if live > 0, else print YOU LOST
        update_ball_position()
        update_paddle_positions()
        screen.update()
        you_won()
        if you_won() or lives == 0:  # End the game/loop when player won/lost
            break


#  Actual command to run the game:

#  screen setup
screen = Screen()
screen.setup(900, 800)  # This set the size of Python window
screen.bgcolor("teal")
#  Game
main()
while 1:  # keep game window opens after the game finished.
    screen.update()
