import turtle

screen = turtle.Screen()
#screen.setup(1500, 1500)

t = turtle.Turtle()
t.speed(10)

countY = 1
countX = 1

for i in range(8):
    for j in range(8):
        if countY % 2 != 0 and countX % 2 != 0:
            t.color("#000000")
            t.begin_fill()        
            for k in range(4):
                t.forward(100)
                t.left(90)
            countX += 1
        elif countY % 2 == 0 and countX % 2 == 0:
            t.color("#000000")
            t.begin_fill()        
            for k in range(4):
                t.forward(100)
                t.left(90)
            countX += 1
        else:
            for k in range(4):
                t.forward(100)
                t.left(90)
            countX += 1
        t.end_fill()
        t.forward(100)
    countY += 1
    t.left(90)
    t.forward(100)
    t.left(90)
    t.forward(800)
    t.left(180)



