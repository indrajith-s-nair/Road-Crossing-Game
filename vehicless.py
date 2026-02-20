from turtle import Turtle,Screen
import random
class vehicle(Turtle):
    def __init__(self):
        super().__init__()
        self.colours=["red", "blue", "green", "yellow", "orange", "purple", "cyan", "magenta", "gold", "navy", "skyblue", "coral", "turquoise"]
        self.coordinates=[]
    def vehicle(self):
            tim=Turtle()
            tim.shape("square")
            tim.color(random.choice(self.colours))
            tim.penup()
            tim.shapesize(random.randint(1,2),random.randint(2,4))
            tim.left(180)
            return tim