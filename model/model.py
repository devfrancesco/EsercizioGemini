import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._tracks = []
        self._idMapT = {}
        self._playlist = []

    def getPlaylist(self, id_canzone, memoria):
        source = self._idMapT[int(id_canzone)]
        parziale = [source]
        bytes = source.Bytes
        if bytes > memoria:
            return []
        componenti = list(nx.node_connected_component(self._graph, source))
        self._ricorsione(parziale, componenti, memoria, bytes, 0)
        return self._playlist

    def _ricorsione(self, parziale, componenti, memoria, somma, pos):
        if len(parziale) > len(self._playlist):
            self._playlist = list(parziale)
        for i in range(pos, len(componenti)):
            nodo_corrente = componenti[i]
            if nodo_corrente not in parziale:
                bytes = nodo_corrente.Bytes + somma
                if bytes <= memoria:
                    parziale.append(nodo_corrente)
                    self._ricorsione(parziale, componenti, memoria, bytes, i +1)
                    parziale.pop()


    def buildGraph(self, genre):
        self._graph.clear()
        self._idMapT = {}
        self._tracks = DAO.getAllTracks(genre)
        for t in self._tracks:
            self._idMapT[t.TrackId] = t
        self._graph.add_nodes_from(self._tracks)
        allEdges = DAO.getAllEdges(genre, self._idMapT)
        for e in allEdges:
            self._graph.add_edge(e.t1, e.t2, weight=e.peso)

    def getGraphDetails(self):
        return len(self._graph.nodes), len(self._graph.edges)

    def getDeltaMassimo(self):
        # 1. Troviamo il peso massimo
        peso_massimo = max(data['weight'] for u, v, data in self._graph.edges(data=True))

        coppie_massime = []
        for u, v, data in self._graph.edges(data=True):
            if data['weight'] == peso_massimo:
                canzone_a, canzone_b = sorted([u, v], key=lambda track: track.Name)
                coppie_massime.append((canzone_a, canzone_b, data['weight']))
        return sorted(coppie_massime, key=lambda x: x[0].Name)

    def getAllGeneri(self):
        return DAO.getAllGenre()