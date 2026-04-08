from ..Node import Node
from typing import List

class Body(Node):
    NAME = "body"

    def __init__(self, children: List[Node] = []):
        self.children = children

    def __str__(self):
        output = f"<{self.NAME}>"
        for child in self.children:
            output += str(child)
        output += f"</{self.NAME}>"
        return output
