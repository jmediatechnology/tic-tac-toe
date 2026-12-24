import pytest

from src.enum.GameType import GameType
from src.input.PickGameType import pick_game_type


@pytest.mark.parametrize(
    ('letter', 'expected'),
    [
        ('h', GameType.HUMAN),
        ('c', GameType.COMPUTER),
        ('j', GameType.COMPUTER),
    ],
)
def test_pick_game_type(monkeypatch, letter, expected):
    monkeypatch.setattr('src.input.PickGameType.getLetter', lambda _prompt='': letter)
    assert pick_game_type() == expected
