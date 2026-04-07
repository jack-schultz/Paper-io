class State:
    def __init__(self, app):
        self.app = app

    def enter(self, options):
        pass

    def exit(self):
        pass

    def handle_event(self, event):
        pass

    def update(self, dt):
        pass

    def draw(self, surface):
        pass
