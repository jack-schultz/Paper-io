class BaseMenu:
    def __init__(self, menu_state):
        self.state = menu_state
        self.app = menu_state.app
        self.elements = []

    def build(self): pass

    def destroy(self):
        for e in self.elements:
            e.kill()
        self.elements.clear()

    def handle_event(self, event): pass
