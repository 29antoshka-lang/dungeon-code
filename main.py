# main.py — перший бій у Dungeon Code
from heroes import Hero
from enemies import Enemy

hero = Hero("Nova", "Маг")
enemy = Enemy("Гоблін", 60, 9)

print("Герой:", hero)
print("Ворог:", enemy)

round_no = 1
while hero.is_alive() and enemy.is_alive():
    print(f"\n--- Раунд {round_no} ---")

    damage = hero.hit(enemy)
    print(f"{hero.name} б'є {enemy.name}: -{damage}  (у ворога {enemy.hp} HP)")

    if enemy.is_alive():
        damage = enemy.hit(hero)
        print(f"{enemy.name} б'є {hero.name}: -{damage}  (у героя {hero.hp} HP)")

    round_no += 1

if hero.is_alive():
    print(f"\nПеремога! {hero.name} залишився з {hero.hp} HP.")
else:
    print(f"\nПоразка... {enemy.name} переміг.")
