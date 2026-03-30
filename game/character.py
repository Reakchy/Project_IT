from abc import ABC, abstractmethod

class Character(ABC):
    """Абстрактный класс персонажа"""

    def __init__(self, name: str, hp: int, attack_power: int):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    @abstractmethod
    def attack(self, target):
        pass

    def is_alive(self):
        return self.hp > 0

    def __str__(self):
        return f"{self.name} (HP: {self.hp})"


class Warrior(Character):
    def attack(self, target):
        damage = self.attack_power
        print(f"{self.name} наносит {damage} урона {target.name}")
        target.hp -= damage


class Mage(Character):
    def attack(self, target):
        damage = self.attack_power * 1.5
        print(f"{self.name} заклинанием наносит {damage} урона {target.name}")
        target.hp -= damage