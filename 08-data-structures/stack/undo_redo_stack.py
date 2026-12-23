class UndoSystem:

    def __init__(self):
        self.action_stack = []
        self.undo_stack = []

    def perform(self, action):

        self.action_stack.append(action)

        # New action clears redo history
        self.undo_stack.clear()

        print("Performed:", action)

    def undo(self):

        if not self.action_stack:
            print("Nothing to undo")
            return

        action = self.action_stack.pop()
        self.undo_stack.append(action)

        print("Undo:", action)

    def redo(self):

        if not self.undo_stack:
            print("Nothing to redo")
            return

        action = self.undo_stack.pop()
        self.action_stack.append(action)

        print("Redo:", action)

    def display(self):

        print("Actions:", self.action_stack)
        print("Undo/Redo:", self.undo_stack)


system = UndoSystem()

system.perform("Type A")
system.perform("Type B")
system.perform("Type C")

system.display()

system.undo()
system.display()

system.redo()
system.display()