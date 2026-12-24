import pytest

from src.input.PickNames import pick_names


@pytest.mark.parametrize(
    ("mocked_names", "expected_names"),
    [
        (["player", "computer"], ("Player", "Computer")),
        (["", ""], ("Hero", "Computer")),
    ],
)
def test_pick_names(monkeypatch, mocked_names, expected_names):
    mocked_values = iter(mocked_names)
    monkeypatch.setattr('src.input.PickNames.getString', lambda _prompt='': next(mocked_values))

    assert pick_names() == expected_names

def test_pick_names_retries_when_names_match(monkeypatch, capsys):
    mocked_values = iter(['sam', 'sam', 'alex'])
    monkeypatch.setattr('src.input.PickNames.getString', lambda _prompt="": next(mocked_values))

    result = pick_names()
    captured = capsys.readouterr()

    assert result == ('Sam', 'Alex')
    assert 'Name Sam is taken, pick a different enemy name.' in captured.out
