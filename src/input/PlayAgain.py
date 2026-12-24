from src.input.getLetter import getLetter

def play_again() -> bool :
    again: str = getLetter('Play again (Y/N) [N]: ')
    match again:
        case 'y' | 'Y':
            return True
        case 'n' | 'N':
            return False
        case _:
            return False
