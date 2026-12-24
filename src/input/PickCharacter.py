from src.enum.Character import Character
from src.input.getLetter import getLetter

def pick_character(names: tuple[str, str]) -> Character :
    letter: str = getLetter(f'Pick character for player {names[0]} (X/O) [X]: ')
    match letter:
        case 'X' | 'x':
            return Character.X
        case 'O' | 'o':
            return Character.O
        case _:
            return Character.X
