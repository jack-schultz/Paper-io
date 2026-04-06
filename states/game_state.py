import pygame
from states.base_state import State


class GameState(State):
    def __init__(self, game):
        super().__init__(game)
        self.font = pygame.font.SysFont("arial", 30)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.game.states.pop()  # return to menu

    def update(self, dt):
        pass

    def draw(self, surface):
        surface.fill((0, 0, 0))
        text = self.font.render("Gameplay - Press ESC to return", True, (255, 255, 255))
        surface.blit(text, (100, self.game.screen.get_height() // 2))
