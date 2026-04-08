from ..Node import Node
from .Body import Body
from .Head import Head

class Page(Node):
    NAME = "html"

    def __init__(self, 
        head: Head,
        body: Body,
        lang: str = "en"
    ):
        self.head = head
        self.body = body
        self.lang = lang


    def __str__(self):
        return f"<{self.NAME} lang=\"{self.lang}\">{self.head}{self.body}</{self.NAME}>"