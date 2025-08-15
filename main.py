from turtle import Screen,Turtle
import time
from snake import Snake
from food import Food
from scoreboard import Scoreboard


s= Screen()
s.setup(600,600)
s.bgcolor("black")
s.title("Snake Game")

s.tracer(0)
s.listen()
snake = Snake()
food = Food()
score = Scoreboard()


s.onkey(snake.up,"Up")
s.onkey(snake.down,"Down")
s.onkey(snake.right,"Right")
s.onkey(snake.left,"Left")

on = True
while on:
    s.update()
    time.sleep(0.1)
    snake.move()
    #Food
    if snake.head.distance(food)<15:
        food.refresh()
        snake.extend()
        score.increase_score()
    #Wall
    if snake.head.xcor()>290 or snake.head.xcor()<-290 or snake.head.ycor()>290 or snake.head.ycor()<-290:
        on = False
        score.game_over()
    #tail
    for block in snake.box[1:]:
        if snake.head.distance(block) < 10:
            on = False
            score.game_over()








s.exitonclick()

