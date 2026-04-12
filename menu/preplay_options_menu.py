import pygame
import pygame_gui
from menu.base_menu import BaseMenu
from states.game_state import GameState


class PreplayOptionsMenu(BaseMenu):
    def build(self):
        self.player_count = 1
        self.ai_count = 1

        self.start_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(300, 200, 200, 50),
            text="Start Game",
            manager=self.state.ui_manager
        )
        self.elements.append(self.start_button)

        self.player_dropdown = pygame_gui.elements.UIDropDownMenu(
            options_list=["1", "2", "3", "4"],
            starting_option="1",
            relative_rect=pygame.Rect(300, 270, 200, 40),
            manager=self.state.ui_manager
        )
        self.elements.append(self.player_dropdown)

        self.ai_dropdown = pygame_gui.elements.UIDropDownMenu(
            options_list=["0", "1", "2", "3", "4"],
            starting_option="1",
            relative_rect=pygame.Rect(300, 320, 200, 40),
            manager=self.state.ui_manager
        )
        self.elements.append(self.ai_dropdown)

        self.back_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(300, 380, 200, 50),
            text="Back",
            manager=self.state.ui_manager
        )
        self.elements.append(self.back_button)

    def handle_event(self, event):
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.start_button:
                self.state.app.state_stack.push(
                    GameState(
                        self.state.app,
                        self.player_count,
                        self.ai_count
                    )
                )

            elif event.ui_element == self.back_button:
                self.state.menu_stack.pop()

        elif event.type == pygame_gui.UI_DROP_DOWN_MENU_CHANGED:
            if event.ui_element == self.player_dropdown:
                self.player_count = int(event.text)

            elif event.ui_element == self.ai_dropdown:
                self.ai_count = int(event.text)