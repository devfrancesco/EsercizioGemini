import math

import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists = []
        self._idMapA = {}
        self._bestPath = []
        self._bestWeight = 0

    def getBestPath(self, id):
        self._bestWeight = 0
        self._bestPath = []
        source = self._idMapA[int(id)]
        parziale = [source]
        self._ricorsione(parziale, 1000, 0)
        return self._bestPath, self._bestWeight

    def _ricorsione(self, parziale, peso_ultimo_arco, peso_totale):
        if len(parziale) > len(self._bestPath):
            self._bestPath = list(parziale)
            self._bestWeight = peso_totale
        nodo_corrente = parziale[-1]
        for vicino in self._graph.neighbors(nodo_corrente):
            if vicino not in parziale:
                peso_corrente = self._graph[nodo_corrente][vicino]['weight']
                if peso_corrente < peso_ultimo_arco:
                    parziale.append(vicino)
                    self._ricorsione(parziale,peso_corrente, peso_totale + peso_corrente)
                    parziale.pop()

    def getAllNazioni(self):
        return DAO.getAllNations()

    def buildGraph(self, country):
        self._graph.clear()
        self._idMapA = {}
        self._artists = DAO.getAllArtists(country)
        for a in self._artists:
            self._idMapA[a.ArtistId] = a
        self._graph.add_nodes_from(self._artists)
        allEdges = DAO.getAllEdges(country, self._idMapA)
        for e in allEdges:
            self._graph.add_edge(e.a1, e.a2, weight=e.peso)

    def getGraphDetails(self):
        return len(self._graph.nodes), len(self._graph.edges)

    def getMAxNodo(self):
        if len(self._graph.nodes) == 0:
            return None, 0
        artista, sommaMassima = max(self._graph.degree(weight='weight'), key=lambda x: x[1])
        return artista, sommaMassima

    def getTop5Archi(self):
        return sorted([(u, v, data['weight']) for u, v, data in self._graph.edges(data=True)], key=lambda x: x[2], reverse=True)[:5]

