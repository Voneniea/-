from abc import ABC, abstractmethod
from collections import deque

class GraphReader(ABC):
    @abstractmethod
    def load_adjacency_matrix(self, input_data):
        """Загружает матрицу смежности из входных данных (файл или строка)."""
        pass

class GraphWriter(ABC):
    @abstractmethod
    def save_adjacency_list(self, output_data, adj_list):
        """Сохраняет список связности в выходные данные (файл или строка)."""
        pass

class Graph:
    def __init__(self, reader: GraphReader, writer: GraphWriter):
        self.reader = reader
        self.writer = writer
        self.incidence_matrix = None  # Внутреннее: матрица инцидентности

    def load_from_data(self, input_data):
        # Загрузить матрицу смежности через reader
        adj_matrix = self.reader.load_adjacency_matrix(input_data)
        # Конвертировать в матрицу инцидентности
        self.incidence_matrix = self._adj_to_inc(adj_matrix)

    def save_to_data(self, output_data):
        # Конвертировать в список связности
        adj_list = self._inc_to_adj_list(self.incidence_matrix)
        # Сохранить через writer
        self.writer.save_adjacency_list(output_data, adj_list)

    def is_connected(self):
        if self.incidence_matrix is None:
            raise ValueError("Graph not loaded")
        num_vertices = len(self.incidence_matrix)
        if num_vertices == 0:
            return True
        # Конвертируем в adj list для BFS
        adj_list = self._inc_to_adj_list(self.incidence_matrix)
        visited = [False] * num_vertices
        queue = deque([0])
        visited[0] = True
        while queue:
            v = queue.popleft()
            for neighbor in adj_list.get(v, []):
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)
        return all(visited)

    def _adj_to_inc(self, adj_matrix):
        # Конвертация adjacency matrix -> incidence matrix
        num_vertices = len(adj_matrix)
        edges = []
        for i in range(num_vertices):
            for j in range(i + 1, num_vertices):  # Неориентированный
                if adj_matrix[i][j] == 1:
                    edges.append((i, j))
        num_edges = len(edges)
        inc_matrix = [[0] * num_edges for _ in range(num_vertices)]
        for e, (u, v) in enumerate(edges):
            inc_matrix[u][e] = 1
            inc_matrix[v][e] = 1
        return inc_matrix

    def _inc_to_adj_list(self, inc_matrix):
        # Конвертация incidence matrix -> adjacency list
        if not inc_matrix:
            return {}
        num_vertices = len(inc_matrix)
        num_edges = len(inc_matrix[0])
        adj_list = {i: [] for i in range(num_vertices)}
        for e in range(num_edges):
            vertices = [v for v in range(num_vertices) if inc_matrix[v][e] == 1]
            if len(vertices) == 2:
                u, v = vertices
                adj_list[u].append(v)
                adj_list[v].append(u)
        return adj_list