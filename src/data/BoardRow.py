from src.data.Cell import Cell

class BoardRow:
    row = []

    def __init__(self, row: list[Cell]):
        if len(row) != 3:
            raise ValueError('Must be 3 elements long')
        self.row = row

    def get_cell_values(self) -> str:
        cell_values = ''
        for cell in self.row:
            cell_values += str(cell)
        return cell_values
