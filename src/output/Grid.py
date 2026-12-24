from src.data.Board import Board

class Grid:

    def __init__(self, board: Board) -> None:
        self.board = board

    def print(self):
        print(self.get_view())

    def get_view(self) -> str:
        a = self._get_cell_str('A', '_')
        b = self._get_cell_str('B', '_')
        c = self._get_cell_str('C', '_')
        d = self._get_cell_str('D', '_')
        e = self._get_cell_str('E', '_')
        f = self._get_cell_str('F', '_')
        g = self._get_cell_str('G', ' ')
        h = self._get_cell_str('H', ' ')
        i = self._get_cell_str('I', ' ')

        view = f"_{a}_|_{b}_|_{c}_\n_{d}_|_{e}_|_{f}_\n {g} | {h} | {i} \n"
        return view

    def _get_cell_str(self, key: str, default_value: str) -> str:
        cell = self.board.get_cell(key)
        cell_str = str(cell)
        if cell_str == '':
            return default_value
        return cell_str
