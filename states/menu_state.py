import pygame_gui
from menu.main_menu import MainMenu
from menu.menu_stack import MenuStack
from states.base_state import State


class MenuState(State):
    def __init__(self, game):
        super().__init__(game)
        self.ui_manager = None
        self.menu_stack = None

    def enter(self):
        self.ui_manager = pygame_gui.UIManager((self.game.screen.get_width(), self.game.screen.get_height()))
        self.menu_stack = MenuStack(self)
        self.menu_stack.push(MainMenu(self))

    def exit(self):
        self.ui_manager.clear_and_reset()

    def handle_event(self, event):
        self.ui_manager.process_events(event)

        menu = self.menu_stack.peek()
        if menu:
            menu.handle_event(event)

    def update(self, dt):
        self.ui_manager.update(dt)

    def draw(self, surface):
        surface.fill((30, 30, 40))
        self.ui_manager.draw_ui(surface)
