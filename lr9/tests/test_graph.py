import pytest
from graph import Graph
from readers import TxtGraphReaderWriter


def test_graph_is_connected(mocker):
    mock_adj_matrix = [[0, 1, 0], [1, 0, 1], [0, 1, 0]]

    mocker.patch(
        'readers.TxtGraphReaderWriter.load_adjacency_matrix',
        return_value=mock_adj_matrix
    )

    reader = TxtGraphReaderWriter()
    writer = TxtGraphReaderWriter()

    graph = Graph(reader, writer)
    graph.load_from_data("123")

    assert graph.is_connected() is True


def test_graph_save(mocker):
    mock_save = mocker.patch(
        'readers.TxtGraphReaderWriter.save_adjacency_list'
    )

    mock_incidence = [
        [1, 1],
        [1, 0],
        [0, 1]
    ]

    reader = TxtGraphReaderWriter()
    writer = TxtGraphReaderWriter()

    graph = Graph(reader, writer)
    graph.incidence_matrix = mock_incidence

    graph.save_to_data("123")

    expected_adj_list = {0: [1, 2], 1: [0], 2: [0]}
    mock_save.assert_called_once_with("123", expected_adj_list)