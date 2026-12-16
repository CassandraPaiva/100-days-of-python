import turtle
import random
import time

STEP = 20

screen = turtle.Screen()
screen.title("Snake")
screen.bgcolor("black")
screen.setup(600, 600)
screen.tracer(0)  # we redraw the screen manually

def make_turtle(shape, color):
    t = turtle.Turtle(shape)
    t.color(color)
    t.penup()
    return t

head = make_turtle("square", "green")
food = make_turtle("circle", "red")
food.goto(0, 100)

scoreboard = make_turtle("square", "white")
scoreboard.hideturtle()
scoreboard.goto(0, 260)

segments = []
direction = "stop"
score = 0
high_score = 0

def update_scoreboard():
    scoreboard.clear()
    scoreboard.write(f"Score: {score}   High score: {high_score}",
                     align="center", font=("Courier", 20, "normal"))

def go_up():
    global direction
    if direction != "down":
        direction = "up"

def go_down():
    global direction
    if direction != "up":
        direction = "down"

def go_left():
    global direction
    if direction != "right":
        direction = "left"

def go_right():
    global direction
    if direction != "left":
        direction = "right"

def move_head():
    x, y = head.xcor(), head.ycor()
    if direction == "up":
        head.sety(y + STEP)
    elif direction == "down":
        head.sety(y - STEP)
    elif direction == "left":
        head.setx(x - STEP)
    elif direction == "right":
        head.setx(x + STEP)

def reset_game():
    global score, direction
    time.sleep(1)
    head.goto(0, 0)
    direction = "stop"
    for segment in segments:
        segment.goto(1000, 1000)  # move off-screen
    segments.clear()
    score = 0
    update_scoreboard()

screen.listen()
screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "Down")
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "Right")

update_scoreboard()

while True:
    screen.update()

    # Each segment moves to where the one in front of it was
    for i in range(len(segments) - 1, 0, -1):
        segments[i].goto(segments[i - 1].xcor(), segments[i - 1].ycor())
    if segments:
        segments[0].goto(head.xcor(), head.ycor())

    move_head()

    # Hit a wall
    if abs(head.xcor()) > 290 or abs(head.ycor()) > 290:
        reset_game()

    # Hit your own tail
    for segment in segments:
        if segment.distance(head) < 20:
            reset_game()
            break

    # Eat food
    if head.distance(food) < 20:
        food.goto(random.randrange(-280, 281, 20),
                  random.randrange(-280, 281, 20))
        segments.append(make_turtle("square", "light green"))
        score += 10
        high_score = max(score, high_score)
        update_scoreboard()

    time.sleep(0.1)