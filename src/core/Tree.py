from src.node.container.Page import Page

class Tree:
    def __init__(self, root: Page):
        self.root = root

    def save(self, path: str):
        with open(path, "w") as f:
            f.write(str(self.root))