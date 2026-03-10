from dataclasses import dataclass
from typing import List

@dataclass
class Move:
    name: str
    power: int
    accuracy: int
    pp: int
    max_pp: int

    def use(self):
        if self.pp > 0:
            self.pp -= 1
            return True
        return False

@dataclass
class Pokemon:
    name: str
    level: int
    hp: int
    max_hp: int
    attack: int
    defense: int
    speed: int
    moves: List[Move]
    exp: int = 0
    exp_to_next: int = 100

    def is_alive(self) -> bool:
        return self.hp > 0

    def take_damage(self, damage: int):
        self.hp = max(0, self.hp - damage)

    def gain_exp(self, exp: int):
        self.exp += exp
        while self.exp >= self.exp_to_next and self.level < 100:
            self.level_up()

    def level_up(self):
        self.level += 1
        self.exp -= self.exp_to_next
        self.exp_to_next = int(self.exp_to_next * 1.5)
        self.max_hp += 5
        self.attack += 2
        self.defense += 2
        self.speed += 2
        self.hp = self.max_hp

def create_starter_pokemon(name: str, level: int = 5) -> Pokemon:
    moves = [
        Move("撞击", 40, 100, 35, 35),
        Move("电光一闪", 40, 100, 30, 30),
    ]
    base_hp = 45
    return Pokemon(
        name=name,
        level=level,
        hp=base_hp,
        max_hp=base_hp,
        attack=49,
        defense=49,
        speed=65,
        moves=moves
    )
