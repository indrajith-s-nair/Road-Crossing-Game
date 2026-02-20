from turtle import Turtle ,Screen
import random
from vehicless import vehicle
from our_turtle import Shape
def forwarding():
    turtle.forward(10)
screen=Screen()
screen.bgcolor("Black")
screen.setup(500,500)
screen.listen()
screen.title("Road Crossing Game")
screen.listen()
screen.onkey(forwarding,"w")   
flag=True
speed=2
score=1
num=120
scores=Turtle()
scores.penup()
scores.hideturtle()
scores.goto(-230,220)
scores.color("white")
scores.write(f"Level: {score}",align="left",font=("Courier",12,"normal"))
while flag==True:
    
    
    cars=vehicle()
    turtle=Shape()
    lists=[]
    coordinates=[(280,-190),(280,-110),(280,-30),(280,50),(280,130),(280,210)]
    game_is_on=True
    counter=0
    while game_is_on==True:
        if counter%num==0:
            screen.tracer(0)
            car=cars.vehicle()
            car.goto(random.choice(coordinates))
            lists.append(car)
        for i in lists:
            i.forward(speed)
            if i.xcor()<-280:
                i.hideturtle()
                lists.remove(i)
            if i.distance(turtle)<20 :
                jimmy=Turtle()
                jimmy.penup()
                jimmy.hideturtle()
                jimmy.goto(0,0)
                jimmy.color("blue")
                jimmy.write("Game Over",align="center",font=("Courier",24,"normal"))
                game_is_on=False 
                flag=False
        screen.update()
        counter=counter+1        
        if turtle.ycor()>250:
            screen.tracer()
            turtle.penup()
            turtle.goto(0,-230)
            speed=speed+1
            score=score+1
            scores.clear()
            scores.write(f"Level: {score}",align="left",font=("Courier",12,"normal"))
            num=num-5

                            
screen.exitonclick()