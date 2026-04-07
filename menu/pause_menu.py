import pygame
import pygame_gui
from menu.base_menu import BaseMenu


class PauseMenu(BaseMenu):
    def build(self):
        self.elements.append(
            pygame_gui.elements.UIButton(
                relative_rect=pygame.Rect(300, 200, 200, 50),
                text="Resume",
                manager=self.state.ui_manager
            )
        )
        self.elements.append(
            pygame_gui.elements.UIButton(
                relative_rect=pygame.Rect(300, 270, 200, 50),
                text="Main Menu",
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
            if event.ui_element.text == "Resume":
                self._resume()
            elif event.ui_element.text == "Main Menu":
                self.app.state_stack.pop()  # Pop pause menu state
                self.app.state_stack.pop()  # Pop game state
            elif event.ui_element.text == "Quit":
                self.app.running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self._resume()

    def _resume(self):
        self.app.state_stack.pop()
