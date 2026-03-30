from game.character import Character

def battle_round(attacker: Character, defender: Character):
    if not attacker.is_alive() or not defender.is_alive():
        print("Один из персонажей уже мертв.")
        return
    attacker.attack(defender)
    if defender.is_alive():
        print(f"{defender.name} остался с {defender.hp} HP")
    else:
        print(f"{defender.name} повержен!")