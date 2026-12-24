from src.enum.GameDifficulty import GameDifficulty
from src.input.getLetter import getLetter

def pick_game_difficulty() -> GameDifficulty:
    letter: str = getLetter('Pick game difficulty easy or hard (E/H) [H]: ')
    match letter:
        case 'E' | 'e':
            return GameDifficulty.EASY
        case 'H' | 'h':
            return GameDifficulty.HARD
        case _:
            return GameDifficulty.HARD
