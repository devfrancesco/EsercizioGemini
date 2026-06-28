import flet as ft


class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def fillDDNazione(self):
        nazioni = self._model.getAllNazioni()
        for n in nazioni:
            self._view._dd_nazione.options.append(ft.dropdown.Option(n))
        self._view.update_page()

    def handleCreaGrafo(self, e):
        self._view.txt_result.controls.clear()
        nazione = self._view._dd_nazione.value
        if nazione is None:
            self._view.create_alert("Seleziona una nazione")
            return
        self._model.buildGraph(nazione)
        n, e = self._model.getGraphDetails()
        self._view.txt_result.controls.append(ft.Text("Grafo creato correttamente"))
        self._view.txt_result.controls.append(ft.Text(f"Nodi: {n} - Archi: {e}"))
        nodo, sommaMassima = self._model.getMAxNodo()
        if nodo is None:
            self._view.txt_result.controls.append(ft.Text("nessun nodo trovato"))
            self._view.update_page()
            return
        self._view.txt_result.controls.append(ft.Text(f"Nodo massimo: {nodo}, somma massima: {sommaMassima}"))
        top5Archi = self._model.getTop5Archi()
        if len(top5Archi) == 0:
            self._view.txt_result.controls.append(ft.Text("Nessuna top 5 trovata"))
            self._view.update_page()
            return
        for u, v, peso in top5Archi:
            self._view.txt_result.controls.append(ft.Text(f"{u} -> {v} - peso: {peso}"))
        self._view._dd_artista.options.clear()
        self.fillDDArtists()
        self._view.update_page()

    def handleTrovaCammino(self, e):
        self._view.txt_result.controls.clear()
        id = self._view._dd_artista.value
        if id is None:
            self._view.create_alert("Seleziona un artista")
            return
        bestPath, bestWeight = self._model.getBestPath(id)
        self._view.txt_result.controls.append(ft.Text(f"Best peso: {bestWeight}"))
        for a in bestPath:
            self._view.txt_result.controls.append(ft.Text(f"{a}"))
        self._view.update_page()

    def fillDDArtists(self):
        artists = self._model._artists
        for a in artists:
            self._view._dd_artista.options.append(ft.dropdown.Option(key=a.ArtistId, text=a))
        self._view.update_page()