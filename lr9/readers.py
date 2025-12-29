import csv
from io import StringIO
from graph import GraphReader, GraphWriter

class TxtGraphReaderWriter(GraphReader, GraphWriter):
    def load_adjacency_matrix(self, input_data):
        reader = csv.reader(input_data, delimiter=' ')
        matrix = []
        for row in reader:
            matrix.append([int(x) for x in row if x])
        return matrix

    def save_adjacency_list(self, output_data, adj_list):
        # Сохраняем как: vertex: neighbor1 neighbor2 ...
        writer = csv.writer(output_data, delimiter=' ')
        for v, neighbors in sorted(adj_list.items()):
            writer.writerow([v] + neighbors)