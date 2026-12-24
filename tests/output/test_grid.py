from src.data.Board import Board
from src.output.Grid import Grid


class TestGrid:
    def test_grid(self):
        board = Board({
            'A': 'X',
            'B': 'X',
            'C': 'X',
            'D': '',
            'E': '',
            'F': '',
            'G': '',
            'H': 'O',
            'I': 'O'
        })
        grid = Grid(board)
        view = grid.get_view()

        expected = f"_X_|_X_|_X_\n___|___|___\n   | O | O \n"
        assert expected == view
