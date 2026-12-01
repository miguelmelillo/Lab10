import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        if not self._view.importo_medio_minimo.value.isdigit():
            self._view.show_alert("Inserisci un valore valido!")
            return
        else:
            self._model.costruisci_grafo(self._view.importo_medio_minimo.value)
            num_filiali = self._model.get_num_nodes()
            num_collegamenti = self._model.get_num_edges()
            lista_collegamenti = self._model._edges
            self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di filiali: {num_filiali}"))
            self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di collegamenti: {num_collegamenti}"))
            for i in range(len(lista_collegamenti)):
                self._view.lista_visualizzazione.controls.append(ft.Text(f"{i+1}) [{self._model._nodes[lista_collegamenti[i][0]]} -> {self._model._nodes[lista_collegamenti[i][1]]}] -- Importo medio per bonifico: € {lista_collegamenti[i][2]:.2f}"))



