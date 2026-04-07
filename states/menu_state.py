import pygame_gui
from menu.main_menu import MainMenu
from menu.menu_stack import MenuStack
from menu.pause_menu import PauseMenu
from states.base_state import State


class MenuState(State):
    def __init__(self, app):
        super().__init__(app)
        self.ui_manager = None
        self.menu_stack = None
        self.transparent = False

    def enter(self, options):
        self.ui_manager = pygame_gui.UIManager((self.app.screen.get_width(), self.app.screen.get_height()))
        self.menu_stack = MenuStack(self)
        if options == "main_menu":
            self.menu_stack.push(MainMenu(self))
        elif options == "pause_menu":
            self.menu_stack.push(PauseMenu(self))
            self.transparent = True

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
        if not self.transparent:
            surface.fill((30, 30, 40))
        self.ui_manager.draw_ui(surface)
