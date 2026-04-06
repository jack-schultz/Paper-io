import pygame_gui
from menu.main_menu import MainMenu
from menu.menu_stack import MenuStack
from states.base_state import State


class MenuState(State):
    def enter(self):
        self.ui = pygame_gui.UIManager((self.game.screen.get_width(), self.game.screen.get_height()))
        self.menus = MenuStack(self)
        self.menus.push(MainMenu(self))

    def exit(self):
        self.ui.clear_and_reset()

    def handle_event(self, event):
        self.ui.process_events(event)

        menu = self.menus.peek()
        if menu:
            menu.handle_event(event)

    def update(self, dt):
        self.ui.update(dt)

    def draw(self, surface):
        surface.fill((30, 30, 40))
        self.ui.draw_ui(surface)
