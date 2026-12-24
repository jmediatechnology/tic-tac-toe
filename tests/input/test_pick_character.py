import pytest

from src.enum.Character import Character
from src.input.PickCharacter import pick_character


@pytest.mark.parametrize(
    ('letter', 'expected'),
    [
        ('X', Character.X),
        ('O', Character.O),
        ('A', Character.X),
    ],
)
def test_pick_character(monkeypatch, letter, expected):
    monkeypatch.setattr('src.input.PickCharacter.getLetter', lambda _prompt='': letter)
    assert pick_character(('Player-1','Player-2')) == expected
