from typing import Dict

from src.data.Board import Board
from src.data.BoardRow import BoardRow
from src.data.Cell import Cell
from src.data.Player import Player
from src.enum.Character import Character


class GameValidator:
    def __init__(self, board: Board, hero: Player, enemy: Player) -> None:
        self.board = board
        self.hero = hero
        self.enemy = enemy

    def set_board(self, board: Board) -> None:
        self.board = board

    def _get_winner_character(self, *board_rows: BoardRow) -> Character|None:
        for board_row in board_rows:
            values = board_row.get_cell_values()
            if 'XXX' == values:
                return Character.X
            if 'OOO' == values:
                return Character.O

        return None

    def _get_winner_by_character(self, *board_rows: BoardRow) -> Player|None:
        winner_character = self._get_winner_character(*board_rows)

        if winner_character == self.hero.get_character():
            return self.hero

        if winner_character == self.enemy.get_character():
            return self.enemy

        return None

    def _get_horizontal_winner(self) -> Player|None:
        data: Dict[str, Cell] = self.board.get_data()

        boardRowA = BoardRow([data['A'], data['B'], data['C']])
        boardRowB = BoardRow([data['D'], data['E'], data['F']])
        boardRowC = BoardRow([data['G'], data['H'], data['I']])

        return self._get_winner_by_character(boardRowA, boardRowB, boardRowC)

    def _get_vertical_winner(self) -> Player|None:
        data: Dict[str, Cell] = self.board.get_data()

        boardRowA = BoardRow([data['A'], data['D'], data['G']])
        boardRowB = BoardRow([data['B'], data['E'], data['H']])
        boardRowC = BoardRow([data['C'], data['F'], data['I']])

        return self._get_winner_by_character(boardRowA, boardRowB, boardRowC)

    def _get_diagonal_winner(self) -> Player|None:
        data: Dict[str, Cell] = self.board.get_data()

        boardRowA = BoardRow([data['A'], data['E'], data['I']])
        boardRowB = BoardRow([data['G'], data['E'], data['C']])

        return self._get_winner_by_character(boardRowA, boardRowB)

    def _has_horizontal_winner(self) -> bool:
        winner = self._get_horizontal_winner()
        if winner is None:
            return False

        return True

    def _has_vertical_winner(self) -> bool:
        winner = self._get_vertical_winner()
        if winner is None:
            return False

        return True

    def _has_diagonal_winner(self) -> bool:
        winner = self._get_diagonal_winner()
        if winner is None:
            return False

        return True

    def _is_out_of_space(self) -> bool:
        available_cells = self.board.get_available_cells()
        if len(available_cells) == 0:
            return True

        return False

    def is_end_of_game(self) -> bool:
        has_horizontal_winner = self._has_horizontal_winner()
        has_vertical_winner =  self._has_vertical_winner()
        has_diagonal_winner =  self._has_diagonal_winner()
        is_out_of_space = self._is_out_of_space()

        return any([has_horizontal_winner, has_vertical_winner, has_diagonal_winner, is_out_of_space])

    def retrieve_winner(self) -> Player|None:
        horizontal_winner = self._get_horizontal_winner()
        if horizontal_winner is not None:
            return horizontal_winner

        vertical_winner = self._get_vertical_winner()
        if vertical_winner is not None:
            return vertical_winner

        diagonal_winner = self._get_diagonal_winner()
        if diagonal_winner is not None:
            return diagonal_winner

        return None
