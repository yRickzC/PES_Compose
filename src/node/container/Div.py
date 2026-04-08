from ..Node import Node
from typing import List, Literal

class Div(Node):
    NAME = "div"

    def __init__(self, 
        children: List[Node] = [],
        direction: Literal["column", "row"] = "column"
    ):
        self.children = children
        self.direction = direction

    def __str__(self):
        output = f"<{self.NAME} style='display: flex; flex-direction: {self.direction};'>"
        for child in self.children:
            output += str(child)
        output += f"</{self.NAME}>"
        return output