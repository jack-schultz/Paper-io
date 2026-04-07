import pygame
import pygame_gui
from menu.audio_menu import AudioMenu
from menu.base_menu import BaseMenu


class SettingsMenu(BaseMenu):
    def build(self):
        self.elements.append(
            pygame_gui.elements.UIButton(
                pygame.Rect(300, 200, 200, 50),
                "Audio",
                self.menu_state.ui_manager
            )
        )
        self.elements.append(
            pygame_gui.elements.UIButton(
                pygame.Rect(300, 270, 200, 50),
                "Back",
                self.menu_state.ui_manager
            )
        )

    def handle_event(self, event):
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element.text == "Audio":
                self.menu_state.menu_stack.push(AudioMenu(self.menu_state))
            elif event.ui_element.text == "Back":
                self.menu_state.menu_stack.pop()