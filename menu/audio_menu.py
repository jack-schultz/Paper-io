import pygame_gui
import pygame
from menu.base_menu import BaseMenu


class AudioMenu(BaseMenu):
    def build(self):
        self.elements.append(
            pygame_gui.elements.UILabel(
                pygame.Rect(300, 160, 200, 50),
                "Audio Settings",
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
            if event.ui_element.text == "Back":
                self.menu_state.menu_stack.pop()
