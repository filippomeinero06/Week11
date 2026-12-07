import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handleCreateGraph(self, e):
        grafo = self._model.createGraph()

        self._view._lst_result.controls.clear() # Svuoto la lista
        self._view._lst_result.controls.append(ft.Text(f"{grafo}"))

        top_collabs = self._model.get_top_collaborations()
        for collab in top_collabs:
            self._view._lst_result.controls.append(ft.Text(f"{collab}"))


        self._view.update_page()


    def handleConnectedComponent(self, e):
        if self._model._grafo is None:
            self._view.alert("Devi prima creare il grafo!")
            return

        testo = self._view._txtAuthorId.value
        try:
            id_autore = int(testo)
        except ValueError:
            self._view.alert("Devi inserire un intero!")
            return

        if id_autore not in self._model._dizionario_autori:
            self._view.alert("Devi inserire un id valido!")
            return

        nodo_sorgente = self._model._dizionario_autori[id_autore]

        #albero = self._model.calcola_componente_connessa(nodo_sorgente)

        #print(albero.nodes)

        self._view._lst_result.controls.clear()

        lista_nodi = self._model.visita_in_profondita_ricorsiva(nodo_sorgente)
        for nodo in lista_nodi:
            self._view._lst_result.controls.append(ft.Text(f"{nodo}"))

        self._view.update_page()