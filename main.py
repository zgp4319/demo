import pygame
import sys
from config import *
from models.pokemon import Pokemon, Move, create_starter_pokemon
from systems.battle import Battle
from systems.map import Map

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("宝可梦风格游戏")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 24)
        self.large_font = pygame.font.Font(None, 36)
        
        self.state = "map"
        self.player_x = 10
        self.player_y = 7
        self.game_map = Map(20, 15)
        
        self.player_pokemon = create_starter_pokemon("小火龙", 5)
        self.battle = None

    def run(self):
        while True:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if self.state == "map":
                    self.handle_map_input(event.key)
                elif self.state == "battle":
                    self.handle_battle_input(event.key)

    def handle_map_input(self, key):
        dx, dy = 0, 0
        if key == pygame.K_UP:
            dy = -1
        elif key == pygame.K_DOWN:
            dy = 1
        elif key == pygame.K_LEFT:
            dx = -1
        elif key == pygame.K_RIGHT:
            dx = 1
        
        if dx != 0 or dy != 0:
            new_x = self.player_x + dx
            new_y = self.player_y + dy
            if self.game_map.is_walkable(new_x, new_y):
                self.player_x = new_x
                self.player_y = new_y
                
                if self.game_map.tiles[self.player_y][self.player_x].color == (100, 200, 100):
                    if pygame.time.get_ticks() % 10 == 0:
                        self.start_battle()

    def handle_battle_input(self, key):
        if key == pygame.K_1:
            self.battle.player_attack(0)
        elif key == pygame.K_2:
            self.battle.player_attack(1)
        
        if self.battle.is_over():
            self.state = "map"
        else:
            self.battle.enemy_turn()
            if self.battle.is_over():
                self.state = "map"

    def start_battle(self):
        enemy = Pokemon(
            name="野生绿毛虫",
            level=3,
            hp=30,
            max_hp=30,
            attack=35,
            defense=30,
            speed=20,
            moves=[Move("撞击", 40, 100, 35, 35)]
        )
        self.battle = Battle(self.player_pokemon, enemy)
        self.state = "battle"

    def update(self):
        pass

    def render(self):
        self.screen.fill(COLORS['white'])
        
        if self.state == "map":
            self.render_map()
        elif self.state == "battle":
            self.render_battle()
        
        pygame.display.flip()

    def render_map(self):
        for y in range(self.game_map.height):
            for x in range(self.game_map.width):
                tile = self.game_map.tiles[y][x]
                rect = (x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                pygame.draw.rect(self.screen, tile.color, rect)
        
        player_rect = (self.player_x * TILE_SIZE, self.player_y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
        pygame.draw.rect(self.screen, COLORS['red'], player_rect)

    def render_battle(self):
        pygame.draw.rect(self.screen, COLORS['white'], (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        enemy_hp = self.large_font.render(f"敌方: {self.battle.enemy.name} Lv{self.battle.enemy.level}", True, COLORS['black'])
        enemy_hp_bar = f"HP: {self.battle.enemy.hp}/{self.battle.enemy.max_hp}"
        enemy_hp_text = self.font.render(enemy_hp_bar, True, COLORS['black'])
        
        player_hp = self.large_font.render(f"我方: {self.battle.player.name} Lv{self.battle.player.level}", True, COLORS['black'])
        player_hp_bar = f"HP: {self.battle.player.hp}/{self.battle.player.max_hp}"
        player_hp_text = self.font.render(player_hp_bar, True, COLORS['black'])
        
        self.screen.blit(enemy_hp, (50, 50))
        self.screen.blit(enemy_hp_text, (50, 90))
        self.screen.blit(player_hp, (50, 300))
        self.screen.blit(player_hp_text, (50, 340))
        
        menu_y = 400
        for i, move in enumerate(self.player_pokemon.moves):
            move_text = self.font.render(f"{i+1}. {move.name} (PP: {move.pp}/{move.max_pp})", True, COLORS['black'])
            self.screen.blit(move_text, (50, menu_y + i * 30))
        
        if self.battle.log:
            log_text = self.font.render(self.battle.log[-1], True, COLORS['black'])
            self.screen.blit(log_text, (50, 550))
        
        if self.battle.is_over():
            result = self.battle.get_result()
            result_text = self.large_font.render(result, True, COLORS['red'])
            self.screen.blit(result_text, (200, 250))

if __name__ == "__main__":
    game = Game()
    game.run()
