from dataclasses import dataclass
from model.author import Author

@dataclass
class Collaboration:
    a1 : Author # ORM (Object Relational Mapping), anziché memorizzare l'id dell'autore, memorizzo
    a2 : Author # direttamente l'oggetto Author
    p : int

    def __str__(self):
        return f"{self.a1} - {self.a2}: Numero collabs: {self.p}"