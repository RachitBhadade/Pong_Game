from turtle import Turtle

class Paddle(Turtle):

    def __init__(self, position):
        super().__init__() # Fixed typo: super() not supper()
        self.shape("square")
        self.color("white")
        # Turtles are 20x20 by default. This makes it 100x20.
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(position) # Use the tuple (350, 0) or (-350, 0)

    def go_up(self):
        new_y = self.ycor() + 20
        self.goto(self.xcor(), new_y)

    def go_down(self):
        new_y = self.ycor() - 20
        self.goto(self.xcor(), new_y)     