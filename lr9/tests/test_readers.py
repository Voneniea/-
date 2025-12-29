import pytest
from io import StringIO
from readers import TxtGraphReaderWriter

@pytest.fixture
def txt_reader_writer():
    return TxtGraphReaderWriter()

def test_load_adjacency_matrix(txt_reader_writer):
    input_str = "0 1\n1 0"  # 2x2 matrix
    input_data = StringIO(input_str)
    matrix = txt_reader_writer.load_adjacency_matrix(input_data)
    assert matrix == [[0, 1], [1, 0]]


def test_save_adjacency_list(txt_reader_writer):
    adj_list = {0: [1], 1: [0]}
    output_data = StringIO()
    txt_reader_writer.save_adjacency_list(output_data, adj_list)
    expected_lines = ["0 1", "1 0"]
    actual_lines = [line.strip() for line in output_data.getvalue().splitlines()]

    assert actual_lines == expected_lines