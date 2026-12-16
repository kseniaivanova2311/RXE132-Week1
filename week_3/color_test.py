from colorama import Fore, Style
#Kirjuta, mis küsib kasutajalt tema lemmikvärvi ja väljastab selle põhjal tema temperamendi.

#punane -->energiline
#roosa --> romantik
#roheline --> rahulik
#sinine --> keskendunud
#muud --> imeline ükssarvik

color=input("Sisesta oma lemmikvärv: ").lower

#  if color == "punane":
#     print("Sa oled energeline inimene!")
# elif color == "roosa":
#     print("Sa oled romantik inimene!")
# elif color == "roheline":
#     print("Sa oled rahulik inimene!")
# elif color == "sinine":
#     print("Sa oled keskendunud inimene!")
# else:
#     print("Sa oled imeline ükssarvik.")

match color:
    case "punane":
        print(Fore.RED + "Sa oled energeline inimene!")
    case "roosa":
        print(Fore.PINK + "Sa oled romantik inimene!")
    case "roheline":
        print(Fore.GREEN + "Sa oled rahulik inimene!")
    case "sinine":
        print(Fore.BLUE + "Sa oled keskendunud inimene!")
    case _:
        print(Fore.GOLD + "Sa oled imeline ükssarvik!")
