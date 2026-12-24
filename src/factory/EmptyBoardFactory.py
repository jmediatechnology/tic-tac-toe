from src.data.Board import Board

def create_empty_board() -> Board:
    board = Board({
        'A': '',
        'B': '',
        'C': '',
        'D': '',
        'E': '',
        'F': '',
        'G': '',
        'H': '',
        'I': ''
    })
    return board
