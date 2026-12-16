from fight import calculate_hit
from read_from_fily import read_data

hero = read_data(r"week_8\heroes.txt")
villain = read_data(r"week_8\villains.txt")

hero_weapon = read_data(r"week_8\weapon.txt")
villain = read_data(r"week_8\weapon.txt")

hero_hit = calculate_hit(hero, hero_weapon)
villain_hit = calculate_hit(villain, villain_weapon)

print(f"{hero} uses {hero_weapon} and hits with power {hero_hit}.")
print(f"{villain} uses {villain_weapon} and hits with power {villain_hit}.")

if hero_hit > villain_hit:
    print(f"{hero} saves the day!")
elif villain_hit > hero_hit:
    print(f"{villain} and the Dark Side wins!")
else:
    print("It's a tie! .")