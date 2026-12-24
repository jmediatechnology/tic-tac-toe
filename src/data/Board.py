import random
from dataclasses import dataclass
from functools import reduce
from typing import Dict

from src.data.Cell import Cell


@dataclass
class Board:
    valid_keys = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']
    data: Dict[str, Cell]

    def __init__(self, data: Dict[str, str]) -> None:
        self.data = {}
        for key, cell in data.items():
            self.set_cell(key, Cell(cell))

    def get_data(self) -> Dict[str, Cell]:
        return self.data

    def get_available_keys(self) -> list[str]:
        return [k for k in self.data.keys() if self.data[k].is_available()]

    def get_available_keys_as_string(self) -> str:
        return ''.join(self.get_available_keys())

    def set_cell(self, key: str, cell: Cell) -> None:
        if key not in self.valid_keys:
            raise Exception('Invalid key')

        self.data[key] = cell
        return None

    def get_cell(self, key: str) -> Cell:
        cell = self.data.get(key)
        if cell is None:
            raise Exception('Key not found')
        return cell

    def get_available_cells(self) -> Dict[str, Cell]:
        available_cells = {}
        for key, cell in self.data.items():
            if cell.is_available():
                available_cells[key] = cell

        return available_cells

    def get_populated_keys_by_character(self, character: str) -> str:
        def my_reducer(accumulator: str, item: tuple[str, Cell]):
            key, cell = item
            if not cell.is_available() and character == cell.get_value():
                accumulator += key
            return accumulator

        return reduce(my_reducer, self.data.items(), '')

    def is_valid_key(self, key: str) -> bool:
        if key not in self.valid_keys:
            return False

        if key not in self.get_available_keys():
            return False

        return True

    def get_random_key(self) -> str:
        valid_keys = self.get_available_keys()
        letter = random.choice(valid_keys)
        return letter
