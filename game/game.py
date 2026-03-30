from game.factory import CharacterFactory
from game.action import battle_round

class Game:
    def __init__(self):
        self.characters = []

    def add_character(self, character_type: str, name: str):
        character = CharacterFactory.create_character(character_type, name)
        self.characters.append(character)
        print(f"Создан персонаж: {character}")

    def start_battle(self):
        if len(self.characters) < 2:
            print("Недостаточно персонажей для битвы!")
            return

        attacker = self.characters[0]
        defender = self.characters[1]

        print(f"Битва между {attacker.name} и {defender.name} начинается!")
        while attacker.is_alive() and defender.is_alive():
            battle_round(attacker, defender)
            if defender.is_alive():
                battle_round(defender, attacker)
        print("Битва окончена!")