from ..Node import Node


class P(Node):
    NAME = "p"

    def __init__(self, text: str = ""):
        self.text = text

    def __str__(self):
        return f"<{self.NAME}>{self.text}</{self.NAME}>"