#17) შექმენით ფუნქცია რომელიც მიიღებს x და y კორდინატს, შემდეგ კი გადაცემული კორდინატების ადგილას დახაზავს კვადრატს, დავალების შესასრულებლად გამოიყენეთ მოდული: from turtle import *

from turtle import *
def coordinates(x,y):
    penup()
    goto(x,y)
    pendown()
for i in range(4):
    forward(100)
    left(90)

coordinates(50,50)
done()