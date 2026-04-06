import pygame_gui
import pygame
from menu.base_menu import BaseMenu


class AudioMenu(BaseMenu):
    def build(self):
        self.elements.append(
            pygame_gui.elements.UILabel(
                pygame.Rect(300, 200, 200, 50),
                "Audio Settings",
                self.ui
            )
        )
        self.elements.append(
            pygame_gui.elements.UIButton(
                pygame.Rect(300, 270, 200, 50),
                "Back",
                self.ui
            )
        )

    def handle_event(self, event):
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element.text == "Back":
                self.state.menus.pop()
