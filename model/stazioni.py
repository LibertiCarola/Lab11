from dataclasses import dataclass

@dataclass              #dataclas permette di non dover chiamare __init__ inizializzando tutti gli attributi con self
class Stazione:
    id : str
    nome : str
    localita : str


    def __str__(self):
        return f'[{self.id}] {self.nome} ({self.localita})'

    def __hash__(self):
        return hash(self.id)

