from game.character import Warrior, Mage

class CharacterFactory:
    """Создание персонажей через фабрику"""

    @staticmethod
    def create_character(character_type: str, name: str):
        if character_type.lower() == "warrior":
            return Warrior(name=name, hp=100, attack_power=10)
        elif character_type.lower() == "mage":
            return Mage(name=name, hp=80, attack_power=12)
        else:
            raise ValueError(f"Неизвестный тип персонажа: {character_type}")