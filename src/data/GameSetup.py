from src.enum.Character import Character
from src.enum.GameDifficulty import GameDifficulty
from src.enum.GameType import GameType


class GameSetup:
    def __init__(self, game_type: GameType, game_difficulty: GameDifficulty|None, player_names: tuple[str, str], hero_character: Character) -> None:
        self.game_type = game_type
        self.game_difficulty = game_difficulty
        self.player_names = player_names
        self.hero_character = hero_character

    def get_game_type(self) -> GameType:
        return self.game_type

    def get_game_difficulty(self) -> GameDifficulty|None:
        return self.game_difficulty

    def get_player_names(self) -> tuple[str, str]:
        return self.player_names

    def get_hero_character(self) -> Character:
        return self.hero_character
