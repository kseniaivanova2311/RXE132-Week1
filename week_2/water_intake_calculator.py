""" ALUSTA
Päevanorm = 2000 ml
Ühe klaasi suurus = 250 ml
Küsi kasutajalt, mitu klaasi vett ta on joonud
Arvuta joodud vee kogus:
joodud_vett = klaaside_arv × 250
Arvuta protsent:
protsent = joodud_vett / 2000 × 100
Kui protsent < 50  väljasta "Joo rohkem vett, keha vajab seda!"
Muidu kui protsent < 100 väljasta "Tubli, jätka samas vaimus!"
Muidu väljasta "Suurepärane, oled oma päevase eesmärgi täitnud!"
Lõpeta"""

päevanorm = 2000
klaas = 250

klaaside_arv = int(input("Mitu klaasi vett oled juba joonud? "))

joodud_vett = klaaside_arv * klaas
protsent = joodud_vett / päevanorm * 100

print("Oled joonud", protsent, "% päevasest veenormist.")

if protsent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif protsent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")