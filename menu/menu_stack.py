class MenuStack:
    def __init__(self, menu_state):
        self.stack = []
        self.menu_state = menu_state

    def push(self, menu):
        prev_menu = self.peek()
        if prev_menu:
            prev_menu.destroy()
        self.stack.append(menu)
        menu.build()

    def pop(self):
        if self.stack:
            menu = self.stack.pop()
            menu.destroy()
            self.peek().build()

    def peek(self):
        return self.stack[-1] if self.stack else None
