from src.data.Board import Board
from src.data.Cell import Cell
from src.factory.EmptyBoardFactory import create_empty_board

def test_create_demo_board():
    board = create_empty_board()

    assert isinstance(board, Board)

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
    data = board.get_data()

    assert expected_data == data
