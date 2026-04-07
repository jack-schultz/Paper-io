import pygame
from states.base_state import State
import states


class GameState(State):
    def __init__(self, app):
        super().__init__(app)
        self.font = pygame.font.SysFont("arial", 30)

        self.square = pygame.Rect(50, 50, 100, 100)
        self.square_speed = 10
        self.square_velocity = pygame.Vector2(1, 1)
        self.square_velocity = self.square_velocity.normalize() * self.square_speed

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.app.state_stack.push(states.menu_state.MenuState(self.app), options="pause_menu")

    def update(self, dt):
        self.square.move_ip(self.square_velocity)

        if self.square.right > self.app.screen.get_width():
            self.square_velocity.x = -abs(self.square_velocity.x)
        if self.square.left < 0:
            self.square_velocity.x = abs(self.square_velocity.x)
        if self.square.top < 0:
            self.square_velocity.y = abs(self.square_velocity.y)
        if self.square.bottom > self.app.screen.get_height():
            self.square_velocity.y = -abs(self.square_velocity.y)
        print(self.square_velocity)

    def draw(self, surface):
        surface.fill((0, 0, 0))

        pygame.draw.rect(surface, (255, 0, 0), self.square)
