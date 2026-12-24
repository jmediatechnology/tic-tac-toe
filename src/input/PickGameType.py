from src.enum.GameType import GameType
from src.input.getLetter import getLetter

def pick_game_type() -> GameType:
    letter: str = getLetter('Battle computer or human (C/H) [C]: ')
    match letter:
        case 'H' | 'h':
            return GameType.HUMAN
        case 'C' | 'c':
            return GameType.COMPUTER
        case _:
            return GameType.COMPUTER
