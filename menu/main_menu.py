import pygame
import pygame_gui
from menu.base_menu import BaseMenu
from menu.preplay_options_menu import PreplayOptionsMenu
from menu.settings_menu import SettingsMenu


class MainMenu(BaseMenu):
    def build(self):
        self.elements.append(
            pygame_gui.elements.UIButton(
                relative_rect=pygame.Rect(300, 200, 200, 50),
                text="Play",
                manager=self.state.ui_manager
            )
        )
        self.elements.append(
            pygame_gui.elements.UIButton(
                relative_rect=pygame.Rect(300, 270, 200, 50),
                text="Settings",
                manager=self.state.ui_manager
            )
        )
        self.elements.append(
            pygame_gui.elements.UIButton(
                relative_rect=pygame.Rect(300, 340, 200, 50),
                text="Quit",
                manager=self.state.ui_manager
            )
        )

    def handle_event(self, event):
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element.text == "Play":
                self.state.menu_stack.push(PreplayOptionsMenu(self.state))
            elif event.ui_element.text == "Settings":
                self.state.menu_stack.push(SettingsMenu(self.state))
            elif event.ui_element.text == "Quit":
                self.state.app.running = False
