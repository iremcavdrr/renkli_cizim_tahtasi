import turtle

ekran = turtle.Screen()
ekran.title("Klavye ile çizim uygulaması")
ekran.bgcolor("yellow")

kalem = turtle.Turtle()
kalem.shape("turtle")
kalem.speed(0)
kalem.penup()
kalem.goto(0,0)
kalem.pendown()

def up():
    kalem.setheading(90)
    kalem.forward(25)

def down():
    kalem.setheading(270)
    kalem.forward(25)

def right():
    kalem.setheading(0)
    kalem.forward(25)

def left():
    kalem.setheading(180)
    kalem.forward(25)

def kirmizi():
    kalem.color("red")

def mavi():
    kalem.color("blue")

def yesil():
    kalem.color("green")

def kalem_degistir():
    if kalem.isdown():
        kalem.penup()
    else:
        kalem.pendown()

def temizle():
    kalem.clear()
    kalem.penup()
    kalem.goto(0,0)
    kalem.pendown()

def kalinlik_artir():
    mevcut = kalem.pensize()
    kalem.pensize(mevcut + 1)

def kalinlik_azalt():
    mevcut = kalem.pensize()
    kalem.pensize(max(1, mevcut - 1))

ekran.listen()
ekran.onkey(up, "Up")
ekran.onkey(down, "Down")
ekran.onkey(right, "Right")
ekran.onkey(left, "Left")

ekran.onkey(kirmizi, "r")
ekran.onkey(mavi, "b")
ekran.onkey(yesil, "g")
ekran.onkey(kirmizi, "R")
ekran.onkey(mavi, "B")
ekran.onkey(yesil, "G")
ekran.onkey(kalem_degistir, "space")

ekran.onkey(temizle, "c")
ekran.onkey(temizle, "C")

ekran.onkey(kalinlik_artir, "plus")
ekran.onkey(kalinlik_azalt, "minus")

ekran.mainloop()



