import pytest
from assertpy import assert_that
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
    graph.load_from_data("dummy_input")

    assert_that(graph.is_connected()).is_true()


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

    graph.save_to_data("dummy_output")

    expected_adj_list = {0: [1, 2], 1: [0], 2: [0]}
    assert_that(mock_save.call_args[0][0]).is_equal_to("dummy_output")
    assert_that(mock_save.call_args[0][1]).is_equal_to(expected_adj_list)