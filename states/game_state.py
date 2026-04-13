import pygame
from game.player import Player
from states.base_state import State
import states


class BasicAINet:
    """Tiny stand-in for NEAT: prefers stepping onto empty or enemy cells, avoids walls."""
    def activate(self, inputs):
        adj = inputs[3:7]
        scores = []
        for v in adj:
            if v < 0:
                scores.append(-10.0)
            elif v == 0.0:
                scores.append(3.0)
            elif v == 0.5:
                scores.append(1.5)
            else:
                scores.append(0.25)
        return scores


BASIC_AI_NET = BasicAINet()


class GameState(State):
    def __init__(self, app, player_count, ai_count):
        super().__init__(app)
        self.font = pygame.font.SysFont("arial", 30)

        self.grid_size = 20

        self.move_delay = 300
        self.move_event = pygame.USEREVENT
        pygame.time.set_timer(self.move_event, self.move_delay)

        self.grid = {}

        player_options = [
            {"color": "red", "controls": [pygame.K_w, pygame.K_a, pygame.K_s, pygame.K_d]},
            {"color": "blue", "controls": [pygame.K_UP, pygame.K_LEFT, pygame.K_DOWN, pygame.K_RIGHT]},
            {"color": "yellow", "controls": [pygame.K_i, pygame.K_j, pygame.K_k, pygame.K_l]},
        ]
        self.players = pygame.sprite.Group()
        for i in range(player_count):
            self.players.add(Player(self, color=player_options[i]["color"], controls=player_options[i]["controls"]))

        ai_options = [
            {"color": "green", "ai_net": BASIC_AI_NET},
            {"color": "purple", "ai_net": BASIC_AI_NET},
        ]
        for i in range(ai_count):
            self.players.add(Player(self, color=ai_options[i]["color"], controls=None, ai_net=ai_options[i]["ai_net"]))


    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.app.state_stack.push(states.menu_state.MenuState(self.app), options="pause_menu")
        for player in self.players:
            player.handle_event(event)

    def update(self, dt):
        self.players.update(dt)

        for player in self.players.sprites():
            for i, rect in enumerate(player.tail):
                if i == 0:
                    continue
                if player.tail[0].colliderect(rect):
                    player.spawn()

        for player in self.players.sprites():
            for other_player in self.players.sprites():
                if player == other_player:
                    continue
                if player.rect.collidelist(other_player.tail) > 0:
                    other_player.spawn()

    def draw(self, surface):
        surface.fill((100, 100, 200))

        for coord in self.grid:
            pygame.draw.rect(surface, self.grid[coord], pygame.Rect(coord[0], coord[1], self.grid_size, self.grid_size))

        for player in self.players:
            player.draw(surface)