from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        if self._nodes is None:
            self._nodes = DAO.read_filiale()

        self.get_all_edges(threshold)

        for node in self._nodes:
            self.G.add_node(node)

        for edge in self._edges:
            self.G.add_edge(edge[0], edge[1], importo_medio=edge[2])




    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()


    def get_all_edges(self, threshold):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        self._edges = []
        bonifici = DAO.read_bonifico()
        edges = []
        for b in bonifici.values():
            if {b.id_filiale_origine, b.id_filiale_destinazione} not in edges: #or [b.id_filiale_destinazione, b.id_filiale_origine] not in edges:
                edges.append({b.id_filiale_origine, b.id_filiale_destinazione})
        for i in range(len(edges)):
            edges[i] = list(edges[i])
            importo_totale = 0
            n = 0
            for b in bonifici.values():
                if (b.id_filiale_origine == edges[i][0] and b.id_filiale_destinazione == edges[i][1]) or (b.id_filiale_origine == edges[i][1] and b.id_filiale_destinazione == edges[i][0]):
                    importo_totale += float(b.importo)
                    n += 1
            media = importo_totale / n
            edges[i].append(media)
        for i in range(len(edges)):
            if len(edges[i]) == 3:
                if edges[i][2] >= float(threshold):
                    self._edges.append(edges[i])
        self._edges.sort(key=lambda x: x[0])
