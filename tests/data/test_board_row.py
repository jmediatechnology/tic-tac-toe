import pytest

from src.data.BoardRow import BoardRow
from src.data.Cell import Cell


class TestBoardRow:
    def test_inserting_row_with_other_than_3_cells_raises_exception(self):
        with pytest.raises(Exception):
            BoardRow([])

    def test_can_get_cell_values(self):
        board_row = BoardRow([Cell('X'), Cell('X'), Cell('X')])
        cell_values = board_row.get_cell_values()
        assert 'XXX' == cell_values
