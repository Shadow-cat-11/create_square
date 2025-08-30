##import turtle
##t = turtle.Pen()
##def  mycircle(red, green, blue):
##    t.color(red, green, blue)
##    t.begin_fill()
##    t.circle(50)
##    t.end_fill()
##
##mycircle(0.6, 0, 1)
import turtle
t = turtle.Pen()
def mysquare(size):
     for x in range(1, 5):
        t.fd(size)
        t.lt(90)
mysquare(50)
t.reset()
mysquare(25)
mysquare(50)
mysquare(75)
mysquare(100)
mysquare(125)
