from src.data.GameSetup import GameSetup
from src.enum.Character import Character
from src.enum.GameDifficulty import GameDifficulty
from src.enum.GameType import GameType
from src.enum.PlayerType import PlayerType
from src.factory.PlayerFactory import PlayerFactory


class TestPlayerFactory:
    def test_create_hero(self):
        game_type = GameType.COMPUTER
        game_difficulty = GameDifficulty.HARD
        player_names = ('Player-1', 'Player-2')
        character = Character.X
        game_setup = GameSetup(game_type, game_difficulty, player_names, character)

        player_factory = PlayerFactory(game_setup)
        hero = player_factory.create_hero()

        assert hero.get_player_type() == PlayerType.HUMAN
        assert hero.get_name() == 'Player-1'
        assert hero.get_character() == character

    def test_create_computer_enemy(self):
        game_type = GameType.COMPUTER
        game_difficulty = GameDifficulty.HARD
        player_names = ('Player-1', 'Player-2')
        character = Character.X
        game_setup = GameSetup(game_type, game_difficulty, player_names, character)

        player_factory = PlayerFactory(game_setup)
        enemy = player_factory.create_enemy()

        assert enemy.get_player_type() == PlayerType.COMPUTER
        assert enemy.get_name() == 'Player-2'
        assert enemy.get_character() == Character.O

    def test_create_human_enemy(self):
        game_type = GameType.HUMAN
        game_difficulty = None
        player_names = ('Player-1', 'Player-2')
        character = Character.X
        game_setup = GameSetup(game_type, game_difficulty, player_names, character)

        player_factory = PlayerFactory(game_setup)
        enemy = player_factory.create_enemy()

        assert enemy.get_player_type() == PlayerType.HUMAN
        assert enemy.get_name() == 'Player-2'
        assert enemy.get_character() == Character.O

    def test_create_computer_enemy_while_hero_is_sign_o(self):
        game_type = GameType.COMPUTER
        game_difficulty = GameDifficulty.HARD
        player_names = ('Player-1', 'Player-2')
        character = Character.O
        game_setup = GameSetup(game_type, game_difficulty, player_names, character)

        player_factory = PlayerFactory(game_setup)
        enemy = player_factory.create_enemy()

        assert enemy.get_player_type() == PlayerType.COMPUTER
        assert enemy.get_name() == 'Player-2'
        assert enemy.get_character() == Character.X
