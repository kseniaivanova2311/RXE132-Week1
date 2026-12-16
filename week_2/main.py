""" 
 kirjutame koos programi, mis küsib kasutajalt, mis päev on homme (tööpäev või pühkepäevv), ning väljastab vastuse põhjal sobiva sõnu
Kasutaja sisestab ühe sõna:
"tööpäev"
või "puhkepäev" 
Kui sisestus on "tööpäev", siis kuvatakse ekraanile tekst:
Ma lähen magama, head ööd!
Kui sisestus on "puhkepäev", siis kuvatakse ekraanile tekst:
Veel üks osa Netflixist
"""
#Alusta programmi.
#Küsi kasutajalt: "Mis päev on homme? (tööpäev/pühkepäev)".
#Salvesta vastus muutujasse day.
#Kui day on võrdne sõnaga "tööpäev", siis väljesta ekraanile tekst: "Ma lähen magama, head ööd!".
#Kui day on võrdne sõnaga "puhkepäev", siis väljesta ekraanile tekst: "Veel üks osa Netflixist".
#Muidu (kui sisestus ei olnud õige), siis väljesta ekraanile "Vale väärtus".
#Lõpeta programm.



""" day = input("Mis päev on homme? (tööpäev/puhkepäev): ")

if day == "tööpäev":
    print("Ma lähen magama, head ööd!")
elif day == "puhkepäev":
    print("Veel üks osa Netflixist")
else:
    print("Vale väärtus") 
 """



""" #Finantsnõustaja
#Sa tahad osta endale uus Iphone 17 pro, aga sa oled otsustanud, et kreditti sa ei võta. Selle asemel oled sa palkanud range ja vastutustundliku finantsnõustaja programmi kujul.
#See programm:
#- küsib, kui palju sul on praegu raha,
#- võrdleb seda Iphone 17 pro hinnaga (näiteks 2 500 eurot),
#ja annab sulle täiesti ratsionaalse, emotsioonideta soovituse.

print("Tere tulemast programmi 'Finantsnõustaja'!")
print("Sinu isiklik nõustaja, et tee emotsioonalsed oste.")
      

money = int(input("Kui palju raha sul on praegu?"))


if money < 2500:
    print("Sul pole veel piisavalt raha. Ole kannatlik ja kogu edasi!")
elif money == 2500:
    print("palju õnne, saad osta uue Iphone 17 Pro sularahas!")
else:
    print("Saad osta iphone 17 Pro ja veel jääb raha üle.") """


""" #Sammulugeja

""" #sul on eesmärk teha iga pärv 10 000 sammu. Programm küsib, mitu sammu ta on juba teinud,arvutab täitmise protsendi ja annab tagasisidest.
-Kui protsent < 50: "Alles poolel teel, liigu edasi!"
-kui protsent < 75: "Tubli, oled peaaegu kohal!"
-Kui protsent >= 100:"Palju õnne, oled omaeesmärgi täitnud!" """

goal = 10000
steps = int(input("Mitu sammu sa oled juba teinud? "))

percent = (steps/goal) * 100

print(f"{percent}%")

if percent < 50:
    print("Alles poolel teel, liigu edasi!")
elif percent < 75: #else if
    print("Tubli, oled peaaegu kohal!")
elif print < 100:
    print("Suurepärane, oled omaeesmärgi täitnud!")
else:
    print("Palju õnne, oled omaeesmärgi täitnud!") """