import pytest

from src.input.PlayAgain import play_again


@pytest.mark.parametrize(
    ('letter', 'expected'),
    [
        ('y', True),
        ('Y', True),
        ('n', False),
        ('N', False),
        ('x', False),
    ],
)
def test_play_again(monkeypatch, letter, expected):
    monkeypatch.setattr('src.input.PlayAgain.getLetter', lambda _prompt="": letter)
    assert play_again() is expected
