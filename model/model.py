import networkx as nx
from database.dao import Dao

class Model:
    def __init__(self):
        self._lista_autori = []
        self._dizionario_autori = {}
        self._grafo = None

    def createGraph(self):
        if len(self._lista_autori) != 0:
            pass
        else:   # Non ancora letti
            self._lista_autori = Dao.read_all_authors()

            for autore in self._lista_autori:
                self._dizionario_autori[autore.author_id] = autore


        # Posso restituire il grafo
        if self._grafo is not None:
            return self._grafo
        # Oppure costruirlo, se già non l'ho fatto
        self._grafo = nx.Graph()

        # Aggiungo i nodi
        self._grafo.add_nodes_from(self._lista_autori)  # Gli autori devono essere oggetti hashable (fatto nella classe)

        # Aggiungo gli archi
        collaborations = Dao.read_all_collaborations(self._dizionario_autori)
        for collaboration in collaborations:
            self._grafo.add_edge(collaboration.a1, collaboration.a2, peso=collaboration.p)

        return self._grafo


    def get_top_collaborations(self):
        collabs = Dao.read_all_collaborations(self._dizionario_autori)

        sorted_collabs = sorted(collabs, key=lambda collab: collab.p, reverse=True)

        top_collabs = []
        for i in range(20):
            top_collabs.append(sorted_collabs[i])

        return top_collabs


    def get_authorships(self):
        rows = Dao.read_all_authorships()
        for row in rows:
            publication_id = row["publication_id"]
            author_id = row["author_id"]
            print(f"{publication_id} {author_id}")


    def createGraphWithSimpleSQL(self):
        if len(self._lista_autori) != 0:
            pass
        else:  # Non ancora letti
            self._lista_autori = Dao.read_all_authors()

            for autore in self._lista_autori:
                self._dizionario_autori[autore.author_id] = autore

        # Posso restituire il grafo
        if self._grafo is not None:
            return self._grafo
        # Oppure costruirlo, se già non l'ho fatto
        self._grafo = nx.Graph()

        # Aggiungo i nodi
        self._grafo.add_nodes_from(self._lista_autori)  # Gli autori devono essere oggetti hashable (fatto nella classe)

        # Aggiungo gli archi
        authorships = Dao.read_all_authorships()

        # Creo un dizionario dove ogni chiave è l'id pubblicazione, e per ogni pubblicazione memorizzo
        # una lista di oggetti di tipo Author
        authors_by_publication = {}
        for row in authorships:
            publication_id = row["publication_id"]
            author_id = row["author_id"]
            if publication_id not in authors_by_publication:    # Se la lista non c'è ancora
                authors_by_publication[publication_id] = [] # La creo vuota

            authors_by_publication[publication_id].append(self._dizionario_autori[author_id])   # Popolo


        for coauthors in authors_by_publication.values():
            for i in range(len(coauthors)):
                for j in range(i+1, len(coauthors)):
                    a1 = coauthors[i]
                    a2 = coauthors[j]
                    if self._grafo.has_edge(a1, a2):
                        self._grafo[a1][a2]["peso"] += 1
                    else:
                        self._grafo.add_edge(a1, a2, peso=1)

        return self._grafo