import random
from collections import deque
import pygame

def is_point_in_polygon(point, polygon):
    """Uses the ray-casting algorithm to determine if a point is in the polygon."""
    x_intersections = 0
    px, py = point
    n = len(polygon)

    for i in range(n):
        x1, y1 = polygon[i]
        x2, y2 = polygon[(i + 1) % n]  # Wrap around to the first point for the last segment

        # Check if point is on the same y-coordinate and between the y-coordinates of the segment
        if (y1 > py) != (y2 > py):
            # Compute the x coordinate of the intersection of the line with the y-coordinate of the point
            x_intersect = (x2 - x1) * (py - y1) / (y2 - y1) + x1

            # Check if the point is to the left of the test point
            if px < x_intersect:
                x_intersections += 1

    # Point is inside if the number of intersections is odd
    return x_intersections % 2 == 1


def points_within_polygon(polygon, grid_size):
    """Returns all integer points within the polygon."""
    min_x = min(polygon, key=lambda p: p[0])[0]
    max_x = max(polygon, key=lambda p: p[0])[0]
    min_y = min(polygon, key=lambda p: p[1])[1]
    max_y = max(polygon, key=lambda p: p[1])[1]
    points_inside = []

    for x in range(int(min_x) // grid_size, (int(max_x) + (grid_size * 3)) // grid_size):
        for y in range(int(min_y) // grid_size, (int(max_y) + grid_size) // grid_size):
            if is_point_in_polygon((x * grid_size, y * grid_size), polygon):
                points_inside.append((x * grid_size, y * grid_size))

    return points_inside


def bfs_shortest_path(grid, start, end, grid_size):
    directions = [(-grid_size, 0), (grid_size, 0), (0, -grid_size), (0, grid_size)]  # Up, Down, Left, Right

    grid_dict = {}
    for location in grid:
        grid_dict[location] = 0

    queue = deque([(start, [start])])
    visited = set([start])

    while queue:
        (r, c), path = queue.popleft()

        if (r, c) == end:
            return path

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if (nr, nc) in grid_dict.keys() and grid_dict[(nr, nc)] == 0 and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append(((nr, nc), path + [(nr, nc)]))

    print("no path found")
    return []


def lighten_color(color, amount=0.3):
    color = pygame.Color(color)
    # Convert to HSLA
    hue, saturation, lightness, alpha = color.hsla
    # Reduce the lightness
    new_lightness = max(0, lightness + (lightness * amount))
    # Return as new Color object
    return pygame.Color(0).from_hsla((hue, saturation, new_lightness, alpha))


class Player(pygame.sprite.Sprite):
    def __init__(self, game_state, color, controls=[pygame.K_UP, pygame.K_LEFT, pygame.K_DOWN, pygame.K_RIGHT], ai_net=None):
        pygame.sprite.Sprite.__init__(self)
        self.game_state = game_state
        self.app = game_state.app
        self.grid = game_state.grid

        self.grid_size = self.game_state.grid_size
        self.color = color
        self.controls = controls

        # Will need to add methods to get inputs, run the net and select the best move direction
        self.ai_net = ai_net
        self._AI_DIRECTIONS = (
            (0, -1),
            (-1, 0),
            (0, 1),
            (1, 0),
        )

        self.image = pygame.surface.Surface((self.grid_size,self.grid_size))
        self.image.fill(lighten_color(color, -0.3))

        self.spawn()

    def spawn(self):
        delete_coords = []
        for coord in self.grid:
            if self.grid[coord] == self.color:
                delete_coords.append(coord)
        for coord in delete_coords:
            self.grid.pop(coord)

        start = (
            random.randint(0, self.app.screen.get_width() // self.grid_size - 1) * self.grid_size,
            random.randint(0, self.app.screen.get_height() // self.grid_size - 1) * self.grid_size
        )
        self.rect = self.image.get_rect()
        self.rect.topleft = start
        self.tail = [self.rect.copy()]

        grid_location = [self.rect.x, self.rect.y]
        for i in range(3):
            i -= 1
            i *= self.grid_size
            for j in range(3):
                j -= 1
                j *= self.grid_size
                self.grid[(grid_location[0] + i, grid_location[1] + j)] = self.color

        self.direction = pygame.math.Vector2(0, 0)
        self.next_direction = pygame.math.Vector2(0, 0)

        self.display_location = pygame.Vector2(self.rect.x, self.rect.y)
        self.attacking = False

    def get_ai_inputs(self):
        # Inputs collected every move frame for AI to make decision.

        head = self.tail[0].topleft
        screen_width = self.app.screen.get_width()
        screen_height = self.app.screen.get_height()

        inputs = [
            1.0 if self.attacking else 0.0,
            float(self.direction.x),
            float(self.direction.y),
        ]
        for dx, dy in self._AI_DIRECTIONS:
            nx, ny = head[0] + dx * self.grid_size, head[1] + dy * self.grid_size
            if nx < 0 or ny < 0 or nx >= screen_width or ny >= screen_height:
                inputs.append(-1.0)
            elif (nx, ny) not in self.grid:
                inputs.append(0.0)
            elif self.grid[(nx, ny)] == self.color:
                inputs.append(1.0)
            else:
                inputs.append(0.5)
        return inputs

    def _ai_direction_allowed(self, dx, dy):
        # Prevents doubling back on itself as is with keyboard controls
        if dx == 0 and dy == -1:
            return not self.direction.y > 0
        if dx == -1 and dy == 0:
            return not self.direction.x > 0
        if dx == 0 and dy == 1:
            return not self.direction.y < 0
        if dx == 1 and dy == 0:
            return not self.direction.x < 0
        return True

    def _apply_ai_net_choice(self):
        if hasattr(self.ai_net, "activate"):
            outputs = list(self.ai_net.activate(self.get_ai_inputs()))
        else:
            outputs = list(self.ai_net(self.get_ai_inputs()))

        # Filter invalid moves
        valid_outputs = []
        for i, (dx, dy) in enumerate(self._AI_DIRECTIONS):
            if self._ai_direction_allowed(dx, dy):
                valid_outputs.append(outputs[i])
            else:
                valid_outputs.append(float("-inf"))

        # Choose highest value option
        best = max(range(4), key=lambda i: valid_outputs[i])

        next_direction = self._AI_DIRECTIONS[best]
        self.next_direction.x = next_direction[0]
        self.next_direction.y = next_direction[1]

    def update(self, dt):
        movement = (self.grid_size / (self.game_state.move_delay / 1000)) * dt

        self.display_location.x += movement * self.direction.x
        self.display_location.y += movement * self.direction.y

        self.rect.topleft = self.display_location

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and self.controls and self.ai_net is None:
            if event.key == self.controls[0]:
                if not self.direction.y > 0:
                    self.next_direction.x = 0
                    self.next_direction.y = -abs(1)
            if event.key == self.controls[1]:
                if not self.direction.x > 0:
                    self.next_direction.x = -abs(1)
                    self.next_direction.y = 0
            if event.key == self.controls[2]:
                if not self.direction.y < 0:
                    self.next_direction.x = 0
                    self.next_direction.y = abs(1)
            if event.key == self.controls[3]:
                if not self.direction.x < 0:
                    self.next_direction.x = abs(1)
                    self.next_direction.y = 0

        if event.type == self.game_state.move_event:
            self._move()
            if self.ai_net:
                self._apply_ai_net_choice()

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
        if self.attacking:
            for rect in self.tail:
                pygame.draw.rect(surface, lighten_color(self.color, 0.5), rect)
        surface.blit(self.image, self.rect)

    def capture(self):
        # Head and tail to color to allow bfs search to connect the points through the color
        head_coord = self.tail[0].topleft
        self.grid[head_coord] = self.color
        tail_coord = self.tail[-1].topleft
        self.grid[tail_coord] = self.color

        # Close polygon with path through color
        polygon = bfs_shortest_path(
            grid=[point for point, color in self.grid.items() if color == self.color],
            start=self.tail[0].topleft,
            end=self.tail[-1].topleft,
            grid_size=self.grid_size
        )

        # Add tail to polygon and fill
        for rect in self.tail:
            coord = rect.topleft
            polygon.append(coord)
            self.grid[coord] = self.color

        # Calculate every point in the polygon
        inside_coords = points_within_polygon(polygon, self.grid_size)

        # Fill
        for coord in inside_coords:
            self.grid[coord] = self.color

        # Reset to normal
        self.attacking = False
        self.tail = [self.tail[0].copy()]
