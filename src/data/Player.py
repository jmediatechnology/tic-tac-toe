from src.enum.Character import Character
from src.enum.PlayerType import PlayerType

class Player:
    def __init__(self, player_type: PlayerType, name: str, character: Character) -> None:
        self.player_type = player_type
        self.name = name
        self.character = character

    def get_player_type(self) -> PlayerType:
        return self.player_type

    def get_name(self) -> str:
        return self.name

    def get_character(self) -> Character:
        return self.character
