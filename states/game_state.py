import pygame
from game.player import Player
from states.base_state import State
import states


class GameState(State):
    def __init__(self, app):
        super().__init__(app)
        self.font = pygame.font.SysFont("arial", 30)

        self.grid_size = 20

        self.move_delay = 300
        self.move_event = pygame.USEREVENT
        pygame.time.set_timer(self.move_event, self.move_delay)

        self.grid = {}

        self.players = pygame.sprite.Group()
        self.players.add(Player(self, "red"))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.app.state_stack.push(states.menu_state.MenuState(self.app), options="pause_menu")
        for player in self.players:
            player.handle_event(event)

    def update(self, dt):
        self.players.update(dt)

    def draw(self, surface):
        surface.fill((100, 100, 200))

        for coord in self.grid:
            pygame.draw.rect(surface, self.grid[coord], pygame.Rect(coord[0], coord[1], self.grid_size, self.grid_size))

        for player in self.players:
            player.draw(surface)