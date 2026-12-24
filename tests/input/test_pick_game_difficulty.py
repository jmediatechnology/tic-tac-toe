import pytest

from src.enum.GameDifficulty import GameDifficulty
from src.input.PickGameDifficulty import pick_game_difficulty


@pytest.mark.parametrize(
    ('letter', 'expected'),
    [
        ('e', GameDifficulty.EASY),
        ('h', GameDifficulty.HARD),
        ('m', GameDifficulty.HARD),
    ],
)
def test_pick_game_difficulty(monkeypatch, letter, expected):
    monkeypatch.setattr('src.input.PickGameDifficulty.getLetter', lambda _prompt='': letter)
    assert pick_game_difficulty() == expected
