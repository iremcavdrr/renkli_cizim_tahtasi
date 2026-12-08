import random
import time
import turtle


ekran = turtle.Screen()
ekran.title("Renkli Hedef Oyunu")
ekran.setup(width=600, height=500)
ekran.bgcolor("black")
ekran.tracer(0)


hedef = turtle.Turtle()
hedef.shape("circle")
hedef.shapesize(2.5)
hedef.penup()
hedef.speed(0)


yazi = turtle.Turtle()
yazi.color("white")
yazi.penup()
yazi.hideturtle()
yazi.speed(0)


puanlar = {
    "green": 10,
    "blue": 20,
    "red": -10,
}
renkler = ["green", "blue", "red"]

skor = 0
oyun_bitti = False


def skoru_yaz(kalan_sure):
    yazi.clear()
    yazi.goto(0, 210)
    yazi.write(
        f"Skor: {skor}   |   Süre: {kalan_sure} sn",
        align="center",
        font=("Arial", 16, "bold"),
    )


def hedefi_tasi():
    if oyun_bitti:
        return

    x = random.randint(-240, 240)
    y = random.randint(-200, 150)
    renk = random.choice(renkler)

    hedef.color(renk)
    hedef.goto(x, y)
    hedef.showturtle()


def tiklama(x, y):
    global skor
    if oyun_bitti:
        return


    if hedef.distance(x, y) <= 30:
        aktif_renk = hedef.fillcolor()
        skor += puanlar[aktif_renk]
        hedefi_tasi()
        ekran.update()



ekran.onclick(tiklama)


hedefi_tasi()
baslangic = time.time()
son_hareket = time.time()

while True:
    simdi = time.time()
    gecen_sure = simdi - baslangic
    kalan_sure = int(30 - gecen_sure)


    if gecen_sure >= 30:
        break

    bekleme_suresi = max(0.3, 1.0 - (skor // 30) * 0.15)

    if simdi - son_hareket >= bekleme_suresi:
        hedefi_tasi()
        son_hareket = simdi

    skoru_yaz(max(0, kalan_sure))
    ekran.update()
    time.sleep(0.02)

oyun_bitti = True
hedef.hideturtle()
yazi.clear()
yazi.goto(0, 0)
yazi.write(
    f"Süre Doldu!\nFinal Skorun: {skor}",
    align="center",
    font=("Arial", 22, "bold"),
)
ekran.update()

ekran.mainloop()