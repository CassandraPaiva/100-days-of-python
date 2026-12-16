import turtle
import time

screen = turtle.Screen()
screen.title("Pong")
screen.bgcolor("black")
screen.setup(800, 600)
screen.tracer(0)

def make_paddle(x):
    paddle = turtle.Turtle("square")
    paddle.color("white")
    paddle.shapesize(stretch_wid=5, stretch_len=1)  # 100 tall, 20 wide
    paddle.penup()
    paddle.goto(x, 0)
    return paddle

left_paddle = make_paddle(-350)
right_paddle = make_paddle(350)

ball = turtle.Turtle("circle")
ball.color("white")
ball.penup()
ball_dx = 5   # horizontal speed per frame
ball_dy = 5   # vertical speed per frame

scoreboard = turtle.Turtle()
scoreboard.color("white")
scoreboard.penup()
scoreboard.hideturtle()
scoreboard.goto(0, 250)

left_score = 0
right_score = 0

def update_scoreboard():
    scoreboard.clear()
    scoreboard.write(f"{left_score}     {right_score}",
                     align="center", font=("Courier", 32, "normal"))

def move_paddle(paddle, amount):
    new_y = paddle.ycor() + amount
    if -250 <= new_y <= 250:  # keep the paddle on screen
        paddle.sety(new_y)

def left_up():
    move_paddle(left_paddle, 30)

def left_down():
    move_paddle(left_paddle, -30)

def right_up():
    move_paddle(right_paddle, 30)

def right_down():
    move_paddle(right_paddle, -30)

screen.listen()
screen.onkeypress(left_up, "w")
screen.onkeypress(left_down, "s")
screen.onkeypress(right_up, "Up")
screen.onkeypress(right_down, "Down")

update_scoreboard()

while True:
    screen.update()

    ball.goto(ball.xcor() + ball_dx, ball.ycor() + ball_dy)

    # Bounce off the top and bottom walls
    if ball.ycor() > 290 and ball_dy > 0:
        ball_dy = -ball_dy
    elif ball.ycor() < -290 and ball_dy < 0:
        ball_dy = -ball_dy

    # Bounce off the right paddle
    if ball.xcor() > 330 and ball_dx > 0 and abs(ball.ycor() - right_paddle.ycor()) < 60:
        ball_dx = -ball_dx

    # Bounce off the left paddle
    if ball.xcor() < -330 and ball_dx < 0 and abs(ball.ycor() - left_paddle.ycor()) < 60:
        ball_dx = -ball_dx

    # Ball got past the right paddle: left player scores
    if ball.xcor() > 390:
        left_score += 1
        update_scoreboard()
        ball.goto(0, 0)
        ball_dx = -ball_dx

    # Ball got past the left paddle: right player scores
    if ball.xcor() < -390:
        right_score += 1
        update_scoreboard()
        ball.goto(0, 0)
        ball_dx = -ball_dx

    time.sleep(0.016)  # roughly 60 frames per second