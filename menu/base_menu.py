class BaseMenu:
    def __init__(self, state):
        self.state = state
        self.ui = state.ui
        self.elements = []

    def build(self): pass

    def destroy(self):
        for e in self.elements:
            e.kill()
        self.elements.clear()

    def handle_event(self, event): pass
