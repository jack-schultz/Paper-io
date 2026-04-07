class StateStack:
    def __init__(self):
        self.stack = []

    def push(self, state, options=None):
        self.stack.append(state)
        state.enter(options)

    def pop(self):
        if self.stack:
            state = self.stack.pop()
            state.exit()

    def switch(self, state):
        self.pop()
        self.push(state)

    def peek(self):
        return self.stack[-1] if self.stack else None
