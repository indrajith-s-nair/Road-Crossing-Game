from turtle import Turtle,Screen
import random
class Shape(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.color("blue")
        self.speed(0)
        self.penup()
        self.goto(0,-230)
        self.left(90)   
        
