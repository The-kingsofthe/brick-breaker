from turtle import Screen
from paddle import Paddle
from ball import Ball
from score import Scoreboard
import time

screen = Screen()
screen.setup(width=800,height=600)
screen.bgcolor("black")
screen.title("Falling shapes Game")
screen.tracer(0)

player_paddle = Paddle((0,-250))
falling_shape = Ball()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player_paddle.go_left, "Left")
screen.onkey(player_paddle.go_right, "Right")

game_on = True
shape_speed = 0.1
while game_on:
    screen.update()
    time.sleep(shape_speed)
    falling_shape.move()
    
    if falling_shape.distance(player_paddle) < 50 and falling_shape.ycor() < -230:
    
        shape_type = falling_shape.shape()
        shape_color = falling_shape.color()[0]
        if shape_type == "turtle":
            if shape_color == "white":
                
              game_on = False
              scoreboard.game_over()
            else:
             points = 5
             scoreboard.increase_score(points)
        elif shape_type == "circle":
            points = 1
            scoreboard.increase_score(points)
        elif shape_type == "square":
            points = 2
            scoreboard.increase_score(points)
        elif shape_type == "triangle":
            scoreboard.reset_score()
        falling_shape.reset_position()
        shape_speed *= 0.9
    if falling_shape.ycor() < -300:
        falling_shape.reset_position()
screen.exitonclick()
        
                        
        