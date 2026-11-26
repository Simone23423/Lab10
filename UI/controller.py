import math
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
        try:
            threshold = float(self._view.importo_medio_minimo.value)

            if not math.isfinite(threshold):
                raise ValueError

        except (ValueError, TypeError):
            self._view.show_alert("Inserire un importo valido!")
            return

        self._model.costruisci_grafo(threshold)

        self._view.lista_visualizzazione.controls.clear()

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di filiali: {self._model.get_num_nodes()}")
        )

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di collegamenti: {self._model.get_num_edges()}")
        )

        self._view.lista_visualizzazione.controls.append(
            ft.Divider()
        )

        for nodo1, nodo2, dati in self._model.get_all_edges():
            self._view.lista_visualizzazione.controls.append(
                ft.Text(
                    f"{nodo1} - {nodo2}: {dati['weight']:.2f} €"
                )
            )

        self._view.update()
