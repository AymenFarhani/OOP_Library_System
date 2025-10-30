class Book:
    def __init__(self, title:str, author:str, year:int, id: int | None = None):
        self._id = id
        self.title = title
        self.author = author
        self.year = year

    @property
    def id(self):
       return self._id
    
    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r}, {self.year}, id={self._id})"