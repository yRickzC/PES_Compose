from typing import Type, List, Union


class Node:
    NAME: str | None = None
    
    def encapsulate(self, content: str) -> str:
        return f"<{self.NAME}>{content}</{self.NAME}>"

    def __str__(self):
        if self.children == []:
            return f"<{self.NAME}/>"

        text = f"<{self.NAME}>"
        for child in self.children:
            text += str(child)
        text += f"</{self.NAME}>"
        return text