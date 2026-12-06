import networkx as nx
import matplotlib.pyplot as plt     #per finestra grafica cgrapho

from database.dao import DAO
from model import tratte


class Model:
    def __init__(self):
        #self.G = nx.Graph()
        self.G = None
        self.stazioni = DAO.get_stazioni()
        self.tratte = DAO.get_tratte()

        self.stazioni = None
        self.tratte = None

        self.stazioni_utili = {}

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        G = nx.Graph()

        if self.stazioni is None:
            self.stazioni = DAO.get_stazioni()
        if self.tratte is None:
            self.tratte = DAO.get_tratte()

        self.stazioni_utili = {}

        for key in self.tratte:
            tratta = self.tratte[key]   #oggetto
        #check anno -> aggiungi nodi e arco
            if tratta.anno <= year:
                tr1 = tratta.id_stazione1
                tr2 = tratta.id_stazione2

                if tr1 not in self.stazioni_utili:
                    self.stazioni_utili[tr1] = self.stazioni[tr1]

                if tr2 not in self.stazioni_utili:
                    self.stazioni_utili[tr2] = self.stazioni[tr2]

                if tr1 not in G:
                    G.add_node(tr1)
                if tr2 not in G:
                    G.add_node(tr2)
                G.add_edge(tr1, tr2)

        for st in self.stazioni_utili:
            print(self.stazioni_utili[st])
        self.G = G

        nx.draw(G,
                with_labels=True,           # etichette
                node_color='lightblue',     # Colore nodi
                node_size=800,              # Dimensione nodi
                font_size=12,               # Dimensione testo
                font_weight='bold')         # Grassetto etichette
        plt.show()


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        lista_stazioni = []
        for st in self.stazioni_utili:
            lista_stazioni.append(self.stazioni_utili[st])
        return lista_stazioni        # lista di oggetti Stazione


    def get_num_neighbors(self, node):          # la chiave ID finisce qui e restituisce il numero di vicini
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        grado_nodo = self.G.degree(node.id)
        return grado_nodo


    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, st_curr):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.
    ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        c = self.get_reachable_recursive(start)
        return a
        """

        a = self.get_reachable_nx_dfs_tree(st_curr)
        b = self.get_reachable_iterative(st_curr)
        c = self.get_reachable_recursive(st_curr)
        return c

    # versione A
    def get_reachable_nx_dfs_tree(self, station):
        if station.id not in self.G:
            return None

        tree = nx.dfs_tree(self.G, station.id)            # Genera l'albero di ricerca in profondità partendo dall'ID della stazione
        lista_ogg_nodi = []
        for n in tree.nodes:
            if n != station.id:
                st = self.stazioni_utili[n]
                lista_ogg_nodi.append(st)
        return lista_ogg_nodi                                   # lista di oggetti

    # versione B
    def get_reachable_iterative(self, station):
        visitati = [station.id]
        da_visitare = []
        trip = set()
        lista_ogg_nodi = []

        while len(visitati) != 0:
            for st in visitati:
                if st not in trip:
                    trip.add(st)
                    vicini = nx.all_neighbors(self.G, st)
                    for v in vicini:
                        if v not in trip:
                            da_visitare.append(v)
            visitati.clear()
            visitati = da_visitare.copy()
            da_visitare.clear()

        trip.discard(station.id)
        for ID in trip:
            lista_ogg_nodi.append(self.stazioni_utili[ID])
        return lista_ogg_nodi


    def get_reachable_recursive(self, station):
        if station.id not in self.G:
            return []
        set_id = set()
        lista_ogg_nodi = []

        new_set = self.recursion(station.id, set_id)
        new_set.discard(station.id)
        for ID in new_set:
            lista_ogg_nodi.append(self.stazioni_utili[ID])
        return lista_ogg_nodi

    def recursion(self, nodo, set_provvisorio):
        vicini = nx.all_neighbors(self.G, nodo)  # è una lista di tutti i ID_vicini di nodo
        for st in vicini:
            if st not in set_provvisorio:
                set_provvisorio.add(st)
                self.recursion(st, set_provvisorio)
        return set_provvisorio