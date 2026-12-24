from src.data.GameSetup import GameSetup
from src.enum.Character import Character
from src.enum.GameDifficulty import GameDifficulty
from src.enum.GameType import GameType


class TestGameSetup:
    def test_game_setup(self):
        game_type = GameType.COMPUTER
        game_difficulty = GameDifficulty.HARD
        player_names = 'Hero', 'Computer'
        hero_character = Character.X
        game_setup = GameSetup(game_type, game_difficulty, player_names, hero_character)

        assert game_setup.get_game_type() is game_type
        assert game_setup.get_game_difficulty() is game_difficulty
        assert game_setup.get_player_names() is player_names
        assert game_setup.get_hero_character() is hero_character
