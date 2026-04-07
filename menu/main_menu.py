import pygame
import pygame_gui
from menu.base_menu import BaseMenu
from menu.settings_menu import SettingsMenu
from states.game_state import GameState


class MainMenu(BaseMenu):
    def build(self):
        self.elements.append(
            pygame_gui.elements.UIButton(
                relative_rect=pygame.Rect(300, 200, 200, 50),
                text="Start Game",
                manager=self.menu_state.ui_manager
            )
        )
        self.elements.append(
            pygame_gui.elements.UIButton(
                relative_rect=pygame.Rect(300, 270, 200, 50),
                text="Settings",
                manager=self.menu_state.ui_manager
            )
        )
        self.elements.append(
            pygame_gui.elements.UIButton(
                relative_rect=pygame.Rect(300, 340, 200, 50),
                text="Quit",
                manager=self.menu_state.ui_manager
            )
        )

    def handle_event(self, event):
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element.text == "Start Game":
                self.menu_state.game.states.push(GameState(self.menu_state.game))
            elif event.ui_element.text == "Settings":
                self.menu_state.menu_stack.push(SettingsMenu(self.menu_state))
            elif event.ui_element.text == "Quit":
                self.menu_state.game.running = False
