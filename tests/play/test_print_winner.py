import pytest

from src.data.GameSetup import GameSetup
from src.data.Player import Player
from src.enum.Character import Character
from src.enum.GameDifficulty import GameDifficulty
from src.enum.GameType import GameType
from src.factory.PlayerFactory import PlayerFactory
from src.output.PrintWinner import print_winner


@pytest.mark.parametrize('game_type, game_difficulty, winner_name, message', [
    (GameType.COMPUTER, GameDifficulty.HARD, 'Hero', '>>> Hero won!'),
    (GameType.COMPUTER, GameDifficulty.HARD, 'Computer', '>>> Hero lost!'),
    (GameType.HUMAN, None, 'Hero', '>>> Hero won!'),
    (GameType.HUMAN, None, 'Hero', '>>> Computer lost!'),
    (GameType.HUMAN, None, 'Computer', '>>> Computer won!'),
    (GameType.HUMAN, None, 'Computer', '>>> Hero lost!')]
)
def test_print_winner(game_type: GameType, game_difficulty: GameDifficulty|None, winner_name, message, capsys):
    player_names = ('Hero', 'Computer')
    character = Character.X
    game_setup = GameSetup(game_type, game_difficulty, player_names, character)

    player_factory = PlayerFactory(game_setup)
    hero: Player = player_factory.create_hero()
    enemy: Player = player_factory.create_enemy()

    match winner_name:
        case 'Hero':
            winner = hero
        case 'Computer':
            winner = enemy
        case _: # pragma: no cover
            winner = hero

    print_winner(winner, hero, enemy, game_setup)
    assert message in capsys.readouterr().out
