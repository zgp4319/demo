import random
from models.pokemon import Pokemon, Move

class Battle:
    def __init__(self, player_pokemon: Pokemon, enemy_pokemon: Pokemon):
        self.player = player_pokemon
        self.enemy = enemy_pokemon
        self.turn = 0
        self.log = []

    def calculate_damage(self, attacker: Pokemon, defender: Pokemon, move: Move) -> int:
        if random.random() > move.accuracy / 100:
            return 0
        
        damage = ((2 * attacker.level / 5 + 2) * move.power * attacker.attack / defender.defense) / 50 + 2
        damage = int(damage * random.uniform(0.85, 1.0))
        return damage

    def player_attack(self, move_index: int) -> str:
        if move_index >= len(self.player.moves):
            return "无效的技能"
        
        move = self.player.moves[move_index]
        if not move.use():
            return "PP不足"
        
        damage = self.calculate_damage(self.player, self.enemy, move)
        self.enemy.take_damage(damage)
        
        result = f"{self.player.name} 使用了 {move.name}！"
        if damage == 0:
            result += " 但没有命中！"
        else:
            result += f" 造成了 {damage} 点伤害！"
        
        self.log.append(result)
        return result

    def enemy_turn(self) -> str:
        if not self.enemy.is_alive():
            return f"野生的 {self.enemy.name} 倒下了！"
        
        move = random.choice(self.enemy.moves)
        move.use()
        
        damage = self.calculate_damage(self.enemy, self.player, move)
        self.player.take_damage(damage)
        
        result = f"野生的 {self.enemy.name} 使用了 {move.name}！"
        if damage == 0:
            result += " 但没有命中！"
        else:
            result += f" 造成了 {damage} 点伤害！"
        
        self.log.append(result)
        return result

    def is_over(self) -> bool:
        return not self.player.is_alive() or not self.enemy.is_alive()

    def get_result(self) -> str:
        if not self.enemy.is_alive():
            exp_gain = self.enemy.level * 10
            self.player.gain_exp(exp_gain)
            return f"胜利！获得了 {exp_gain} 经验值"
        return "失败！你的宝可梦 倒下了"
