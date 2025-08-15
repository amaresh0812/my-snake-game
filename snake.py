from turtle import Turtle


PLACE =[(0,0),(-20,0),(-40,0)]
LEFT =180
RIGHT= 0
UP=90
DOWN=270



class Snake:
    def __init__(self):
        self.box = []
        self.create()
        self.head = self.box[0]
    def create(self):
        for i in PLACE:
            self.add(i)

    def add(self,i):
        t = Turtle("square")
        t.color("white")
        t.penup()
        t.goto(i)
        self.box.append(t)
    def extend(self):
        self.add(self.box[-1].position())


    def move(self):
        for b in range(len(self.box) - 1, 0, -1):
            new_x = self.box[b - 1].xcor()
            new_y = self.box[b - 1].ycor()
            self.box[b].goto(new_x, new_y)
        self.head.forward(20)
    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)
    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)
    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)
    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)
