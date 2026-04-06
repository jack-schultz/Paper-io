import sys
import asyncio
import pygame
from states.state_stack import StateStack
from states.menu_state import MenuState

WIDTH, HEIGHT = 800, 600
FPS = 60


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Paper IO")
        self.clock = pygame.time.Clock()
        self.running = True

        self.states = StateStack()
        self.states.push(MenuState(self))

    async def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                state = self.states.peek()
                if state:
                    state.handle_event(event)

            state = self.states.peek()
            if state:
                state.update(dt)
                state.draw(self.screen)

            pygame.display.flip()

            # Required for pygbag (async yield)
            await asyncio.sleep(0)

        pygame.quit()
        sys.exit()


async def main():
    game = Game()
    await game.run()


if __name__ == "__main__":
    asyncio.run(main())