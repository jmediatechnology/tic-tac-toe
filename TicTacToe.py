from src.data.GameSetup import GameSetup
from src.enum.GameType import GameType
from src.factory.EmptyBoardFactory import create_empty_board
from src.input.PickCharacter import pick_character
from src.input.PickGameDifficulty import pick_game_difficulty
from src.input.PickGameType import pick_game_type
from src.input.PickNames import pick_names
from src.output.AsciiTable import AsciiTable
from src.output.PrintDemoBoard import print_board_for_demo
from src.output.Prints import info
from src.play.play import play

def main():
    print('>>> Starting Tic-Tac-Toe')
    game_type = pick_game_type()
    print('>>> You\'ll battle a: ' + game_type.name)

    game_difficulty = None
    if game_type == GameType.COMPUTER:
        game_difficulty = pick_game_difficulty()
        print('>>> Game difficulty: ' + game_difficulty.name)

    player_names = pick_names()
    info('Hero name: ' + player_names[0])
    info('Enemy name: ' + player_names[1])

    character = pick_character(player_names)
    print('>>> You are: ' + character.value)

    game_setup = GameSetup(game_type, game_difficulty, player_names, character)

    print('>>> Supply moves by key as below \n')
    print_board_for_demo()
    print('>>> Game begins \n')

    game_statistics = play(
        board = create_empty_board(),
        game_setup = game_setup,
    )
    ascii_table = AsciiTable(game_statistics.get_winner_stats())
    info(ascii_table.get_ascii_table())
    info(">>> Thank you for playing!")

if __name__ == '__main__':
    main()
