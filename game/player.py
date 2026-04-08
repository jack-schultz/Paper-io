import pygame


class Player(pygame.sprite.Sprite):
    def __init__(self, game_state, color):
        pygame.sprite.Sprite.__init__(self)
        self.game_state = game_state
        self.app = game_state.app
        self.grid = game_state.grid

        self.grid_size = self.game_state.grid_size
        self.color = color

        self.image = pygame.surface.Surface((self.grid_size,self.grid_size))
        self.image.fill("dark" + color)

        self.rect = self.image.get_rect(topleft=(100, 100))
        self.tail = [self.rect.copy()]

        grid_location = [self.rect.x, self.rect.y]
        for i in range(3):
            i -= 1
            i *= self.grid_size
            for j in range(3):
                j -= 1
                j *= self.grid_size
                self.grid[(grid_location[0] + i, grid_location[1] + j)] = self.color

        self.direction = pygame.math.Vector2(0, 1)
        self.next_direction = pygame.math.Vector2(0, 1)

        self.display_location = pygame.Vector2(self.rect.x, self.rect.y)
        self.attacking = False

    def update(self, dt):
        movement = (self.grid_size / (self.game_state.move_delay / 1000)) * dt

        self.display_location.x += movement * self.direction.x
        self.display_location.y += movement * self.direction.y

        self.rect.topleft = self.display_location

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                if not self.direction.x > 0:
                    self.next_direction.x = -abs(1)
                    self.next_direction.y = 0
            if event.key == pygame.K_RIGHT:
                if not self.direction.x < 0:
                    self.next_direction.x = abs(1)
                    self.next_direction.y = 0
            if event.key == pygame.K_UP:
                if not self.direction.y > 0:
                    self.next_direction.x = 0
                    self.next_direction.y = -abs(1)
            if event.key == pygame.K_DOWN:
                if not self.direction.y < 0:
                    self.next_direction.x = 0
                    self.next_direction.y = abs(1)
            if event.key == pygame.K_SPACE:
                if self.attacking:
                    self.capture()
                else:
                    self.attacking = True

        if event.type == self.game_state.move_event:
            self._move()

    def _move(self):
        if self.attacking:
            self.tail.insert(0, self.tail[0].copy())
        self.tail[0].move_ip(self.direction * self.grid_size)
        self.direction = self.next_direction.copy()
        self.display_location = pygame.Vector2(self.tail[0].topleft)

        if not self.tail[0].topleft in self.grid:
            self.attacking = True
        elif not self.grid[self.tail[0].topleft] == self.color:
            self.attacking = True
        elif self.attacking:
            self.capture()

    def draw(self, surface):
        for rect in self.tail:
            pygame.draw.rect(surface, "green", rect)
        surface.blit(self.image, self.rect)

    def capture(self):

        # capture all of tail
        for rect in self.tail:
            coord = rect.topleft
            print(coord)
            self.grid[coord] = self.color

        # Fill in grid gaps
        # Todo: fill empty areas surrounded with color

        self.attacking = False
        self._reset_tail()

    def _reset_tail(self):
        self.tail = [self.tail[0].copy()]
