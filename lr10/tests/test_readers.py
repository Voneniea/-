import pytest
from assertpy import assert_that
from io import StringIO
from readers import TxtGraphReaderWriter


@pytest.fixture
def txt_reader_writer():
    return TxtGraphReaderWriter()


def test_load_adjacency_matrix(txt_reader_writer):
    input_str = "0 1\n1 0"
    input_data = StringIO(input_str)
    matrix = txt_reader_writer.load_adjacency_matrix(input_data)

    assert_that(matrix).is_length(2)
    assert_that(matrix[0]).contains(0, 1)
    assert_that(matrix[1]).contains(1, 0)


def test_save_adjacency_list(txt_reader_writer):
    adj_list = {0: [1], 1: [0]}
    output_data = StringIO()
    txt_reader_writer.save_adjacency_list(output_data, adj_list)

    expected_lines = ["0 1", "1 0"]
    actual_lines = [line.strip() for line in output_data.getvalue().splitlines()]

    assert_that(actual_lines).is_length(2)
    assert_that(actual_lines).contains("0 1", "1 0")