import pytest
from unittest.mock import Mock
from graph import Graph

@pytest.fixture
def mock_reader():
    reader = Mock()
    reader.load_adjacency_matrix.return_value = [[0, 1, 0], [1, 0, 1], [0, 1, 0]]
    return reader

@pytest.fixture
def mock_writer():
    writer = Mock()
    return writer

def test_graph_is_connected(mock_reader, mock_writer):
    graph = Graph(mock_reader, mock_writer)
    graph.load_from_data("dummy_input")  # Mock ignores input
    assert graph.is_connected() is True
    mock_reader.load_adjacency_matrix.assert_called_once_with("dummy_input")

def test_graph_save(mock_reader, mock_writer):
    graph = Graph(mock_reader, mock_writer)
    graph.load_from_data("dummy")
    graph.save_to_data("dummy_output")
    mock_writer.save_adjacency_list.assert_called_once()  # Check call