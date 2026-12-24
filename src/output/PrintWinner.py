from src.data.GameSetup import GameSetup
from src.data.Player import Player
from src.enum.GameType import GameType
from src.output.Prints import success, error


def print_winner(winner: Player, hero: Player, enemy: Player, game_setup: GameSetup) -> None:
    game_type = game_setup.get_game_type()

    if game_type == GameType.COMPUTER:
        if hero is winner:
            success(f'>>> {hero.get_name()} won!')
        else:
            error(f'>>> {hero.get_name()} lost!')

    if game_type == GameType.HUMAN:
        if hero is winner:
            success(f'>>> {winner.get_name()} won!')
            error(f'>>> {enemy.get_name()} lost!')
        else:
            success(f'>>> {winner.get_name()} won!')
            error(f'>>> {hero.get_name()} lost!')
