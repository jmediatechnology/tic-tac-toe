import pytest

from src.data.Board import Board
from src.data.Cell import Cell
from src.enum.Character import Character


class TestBoard:
    def test_converts_string_to_cell_object(self):
        board = Board({
            'A': '',
            'B': '',
            'C': '',
            'D': '',
            'E': '',
            'F': '',
            'G': '',
            'H': '',
            'I': ''
        })
        actual_data = board.get_data()
        expected_data = {
            'A': Cell(''),
            'B': Cell(''),
            'C': Cell(''),
            'D': Cell(''),
            'E': Cell(''),
            'F': Cell(''),
            'G': Cell(''),
            'H': Cell(''),
            'I': Cell('')
        }
        assert expected_data == actual_data

    def test_invalid_set_cell_key_raises_exception(self):
        with pytest.raises(Exception):
            board = Board({
                'A': '',
                'B': '',
                'C': '',
                'D': '',
                'E': '',
                'F': '',
                'G': '',
                'H': '',
                'I': ''
            })
            board.set_cell('J', Cell('X'))

    def test_can_get_cell(self):
        board = Board({
            'A': '',
            'B': '',
            'C': '',
            'D': '',
            'E': 'X',
            'F': '',
            'G': '',
            'H': '',
            'I': ''
        })
        cell = board.get_cell('E')
        assert Cell('X') == cell

    def test_unknown_key_raises_exception(self):
        with pytest.raises(Exception):
            # Deliberately supplying empty dict to Board
            board = Board({})
            board.get_cell('A')

    def test_can_get_available_keys(self):
        board = Board({
            'A': 'X',
            'B': 'X',
            'C': 'O',
            'D': '',
            'E': 'X',
            'F': '',
            'G': '',
            'H': 'O',
            'I': 'O'
        })
        keys = board.get_available_keys()
        assert ['D', 'F', 'G'] == keys

    def test_can_get_available_cells(self):
        board = Board({
            'A': 'O',
            'B': 'X',
            'C': 'X',
            'D': '',
            'E': 'X',
            'F': '',
            'G': 'O',
            'H': 'O',
            'I': ''
        })
        available_cells = board.get_available_cells()
        assert 3 == len(available_cells)
        assert {'D': Cell(''), 'F': Cell(''), 'I': Cell('')} == available_cells

    def test_get_random_key(self):
        board = Board({
            'A': 'O',
            'B': 'X',
            'C': 'X',
            'D': 'X',
            'E': 'X',
            'F': 'O',
            'G': 'O',
            'H': 'O',
            'I': ''
        })
        key = board.get_random_key()
        assert 'I' == key
        assert key in Board.valid_keys

    def test_get_populated_keys_by_character(self):
        board = Board({
            'A': 'X',
            'B': 'X',
            'C': 'O',
            'D': '',
            'E': 'O',
            'F': '',
            'G': '',
            'H': '',
            'I': 'X'
        })
        populated_keys = board.get_populated_keys_by_character(Character.O.value)
        assert 'CE' == populated_keys

    def test_out_of_bound_key(self):
        board = Board({
            'A': '',
            'B': '',
            'C': '',
            'D': '',
            'E': '',
            'F': '',
            'G': '',
            'H': '',
            'I': ''
        })
        assert False == board.is_valid_key('J')

    def test_unavailable_key(self):
        board = Board({
            'A': 'X',
            'B': '',
            'C': '',
            'D': '',
            'E': '',
            'F': '',
            'G': '',
            'H': '',
            'I': ''
        })
        assert False == board.is_valid_key('A')
