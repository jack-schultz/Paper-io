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
                manager=self.ui
            )
        )
        self.elements.append(
            pygame_gui.elements.UIButton(
                relative_rect=pygame.Rect(300, 270, 200, 50),
                text="Settings",
                manager=self.ui
            )
        )
        self.elements.append(
            pygame_gui.elements.UIButton(
                relative_rect=pygame.Rect(300, 340, 200, 50),
                text="Quit",
                manager=self.ui
            )
        )

    def handle_event(self, event):
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element.text == "Start Game":
                self.state.game.states.push(GameState(self.state.game))
            elif event.ui_element.text == "Settings":
                self.state.menus.push(SettingsMenu(self.state))
            elif event.ui_element.text == "Quit":
                self.state.game.running = False



