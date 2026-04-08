from ..Node import Node

class Head(Node):
    NAME = "head"

    def __init__(self, 
        title:str = "Document", 
        charset:str = "UTF-8",
        viewport_width:str = "device-width",
        viewport_initial_scale:str = "1.0"
    ):
        self.title = title
        self.charset = charset
        self.viewport_width = viewport_width
        self.viewport_initial_scale = viewport_initial_scale

    def __str__(self):
        return f"<{self.NAME}><title>{self.title}</title><meta name=\"viewport\" content=\"width={self.viewport_width}, initial-scale={self.viewport_initial_scale}\"></head>"
