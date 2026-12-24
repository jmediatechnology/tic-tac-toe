from src.data.GameSetup import GameSetup
from src.data.Player import Player
from src.enum.Character import Character
from src.enum.GameType import GameType
from src.enum.PlayerType import PlayerType


class PlayerFactory:
    def __init__(self, game_setup: GameSetup):
        self.game_setup = game_setup

    def create_hero(self) -> Player:
        player_names = self.game_setup.get_player_names()
        hero_character = self.game_setup.get_hero_character()
        return Player(PlayerType.HUMAN, player_names[0], hero_character)

    def create_enemy(self) -> Player:
        player_names = self.game_setup.get_player_names()
        hero_character = self.game_setup.get_hero_character()

        enemy_player_type = PlayerType.COMPUTER
        if self.game_setup.get_game_type() == GameType.HUMAN:
            enemy_player_type = PlayerType.HUMAN

        enemy_character = Character.O
        if hero_character == Character.O:
            enemy_character = Character.X

        return Player(enemy_player_type, player_names[1], enemy_character)
