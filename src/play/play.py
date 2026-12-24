from src.data.Board import Board
from src.data.Cell import Cell
from src.data.GameSetup import GameSetup
from src.data.GameStatistics import GameStatistics
from src.data.Player import Player
from src.enum.GameDifficulty import GameDifficulty
from src.enum.PlayerType import PlayerType
from src.factory.EmptyBoardFactory import create_empty_board
from src.factory.PlayerFactory import PlayerFactory
from src.input.PlayAgain import play_again
from src.ml.ComputerPlayer import ComputerPlayer
from src.output.Grid import Grid
from src.output.PrintDraw import print_draw
from src.output.PrintWinner import print_winner
from src.output.Prints import warning
from src.validator.GameValidator import GameValidator
from third_party.spronck.pcinput import *


def get_key(board: Board, current_player: Player, other_player: Player, game_setup: GameSetup) -> str:
    game_difficulty = game_setup.get_game_difficulty()
    player_type = current_player.get_player_type()

    while True:
        key: str = ''
        if player_type == PlayerType.HUMAN:
            key: str = getLetter(f'{current_player.get_name()} move: ')

        if player_type == PlayerType.COMPUTER:
            if game_difficulty == GameDifficulty.HARD:
                computer_player = ComputerPlayer(board, current_player, other_player)
                key: str = computer_player.get_smart_key()

            if game_difficulty == GameDifficulty.EASY:
                key: str = board.get_random_key()

            print(f'{current_player.get_name()} move: ', key)

        if not board.is_valid_key(key):
            warning('Invalid move: ' + key)
            continue

        if board.is_valid_key(key):
            break

    return key

def play(board: Board, game_setup: GameSetup) -> GameStatistics:
    player_factory = PlayerFactory(game_setup)
    hero: Player = player_factory.create_hero()
    enemy: Player = player_factory.create_enemy()

    game_validator = GameValidator(board, hero, enemy)
    game_statistics = GameStatistics(hero, enemy)

    current_player: Player = hero
    other_player: Player = enemy
    while True:
        key = get_key(board, current_player, other_player, game_setup)
        board.set_cell(key, Cell(current_player.character.value))
        Grid(board).print()

        # switch players for the next turn
        current_player = enemy if current_player is hero else hero
        other_player = hero if other_player is enemy else enemy

        if game_validator.is_end_of_game():
            winner = game_validator.retrieve_winner()

            # handle draw
            if winner is None:
                game_statistics.register_draw()
                print_draw()
                board = create_empty_board()

            # handle winner
            if winner is not None:
                game_statistics.register_winner(winner)

                print_winner(winner, hero, enemy, game_setup)
                board = create_empty_board()

                # The winner may initialize the first move in the next round as a reward.
                current_player = winner

            game_validator.set_board(board)

            if not play_again():
                break

            Grid(board).print()

    return game_statistics
