from dataclasses import dataclass

@dataclass
class Cell:
    valid_values = ['', 'X', 'O']
    value: str

    def __init__(self, value: str) -> None:
        if value not in self.valid_values:
            raise Exception('Invalid Cell')

        self.value = value

    def __str__(self):
        return self.value

    def get_value(self) -> str:
        return self.value

    def is_available(self) -> bool:
        return self.value == ''
