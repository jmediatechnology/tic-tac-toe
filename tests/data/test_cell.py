import pytest

from src.data.Cell import Cell


class TestCell:
    def test_invalid_cell_value_raises_exception(self):
        with pytest.raises(Exception):
            Cell('invalid value')

    def test_empty_string_cell_is_available(self):
        cell = Cell('')
        available = cell.is_available()
        assert True == available

    def test_not_empty_string_cell_is_available(self):
        cell = Cell('X')
        available = cell.is_available()
        assert False == available
