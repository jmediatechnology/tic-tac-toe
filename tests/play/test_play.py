from src.data.GameSetup import GameSetup
from src.enum.Character import Character
from src.enum.GameDifficulty import GameDifficulty
from src.enum.GameType import GameType
from src.factory.EmptyBoardFactory import create_empty_board
from src.play.play import play


def test_hero_draws_against_human_then_quits(monkeypatch, capsys):
    moves = iter('ABCEDFHGI')          # X and O alternate into a draw
    monkeypatch.setattr('src.play.play.getLetter', lambda _p='': next(moves))
    monkeypatch.setattr('src.play.play.play_again', lambda: False)

    game_type = GameType.HUMAN
    game_difficulty = None
    player_names = ('Ann', 'Bob')
    character = Character.X
    game_setup = GameSetup(game_type, game_difficulty, player_names, character)

    stats = play(create_empty_board(), game_setup)

    assert '>>> Draw!' in capsys.readouterr().out
    assert stats.get_winner_stats().get_hero() == ('Ann', 0)
    assert stats.get_winner_stats().get_enemy() == ('Bob', 0)
    assert stats.get_winner_stats().get_draws() == 1

def test_hero_wins_against_human_once_then_quits(monkeypatch, capsys):
    moves = iter('AGEFI')          # X wins diagonally
    monkeypatch.setattr('src.play.play.getLetter', lambda _p='': next(moves))
    monkeypatch.setattr('src.play.play.play_again', lambda: False)

    game_type = GameType.HUMAN
    game_difficulty = None
    player_names = ('Ann', 'Bob')
    character = Character.X
    game_setup = GameSetup(game_type, game_difficulty, player_names, character)

    stats = play(create_empty_board(), game_setup)

    assert '>>> Ann won!' in capsys.readouterr().out
    assert stats.get_winner_stats().get_hero() == ('Ann', 1)
    assert stats.get_winner_stats().get_enemy() == ('Bob', 0)

def test_hero_wins_against_human_twice_and_quits(monkeypatch, capsys):
    moves = iter('EDBFHEFIDA')          # X wins vertically, diagonally
    mocked_play_again_values = iter([True, False])

    monkeypatch.setattr('src.play.play.getLetter', lambda _p='': next(moves))
    monkeypatch.setattr('src.play.play.play_again', lambda: next(mocked_play_again_values))

    game_type = GameType.HUMAN
    game_difficulty = None
    player_names = ('Ann', 'Bob')
    character = Character.X
    game_setup = GameSetup(game_type, game_difficulty, player_names, character)

    stats = play(create_empty_board(), game_setup)

    assert '>>> Ann won!' in capsys.readouterr().out
    assert stats.get_winner_stats().get_hero() == ('Ann', 2)
    assert stats.get_winner_stats().get_enemy() == ('Bob', 0)

def test_human_enemy_wins_and_quits(monkeypatch, capsys):
    moves = iter('ABCEFH')          # 0 wins vertically
    mocked_play_again_values = iter([False])

    monkeypatch.setattr('src.play.play.getLetter', lambda _p='': next(moves))
    monkeypatch.setattr('src.play.play.play_again', lambda: next(mocked_play_again_values))

    game_type = GameType.HUMAN
    game_difficulty = None
    player_names = ('Ann', 'Bob')
    character = Character.X
    game_setup = GameSetup(game_type, game_difficulty, player_names, character)

    stats = play(create_empty_board(), game_setup)

    assert '>>> Ann lost!' in capsys.readouterr().out
    assert stats.get_winner_stats().get_hero() == ('Ann', 0)
    assert stats.get_winner_stats().get_enemy() == ('Bob', 1)

def test_hero_wins_against_easy_computer_and_quits(monkeypatch, capsys):
    human_player_moves = iter('ABC')
    computer_player_moves = iter('IH')
    mocked_play_again_values = iter([False])

    monkeypatch.setattr('src.play.play.getLetter', lambda prompt='': next(human_player_moves))
    monkeypatch.setattr('src.data.Board.Board.get_random_key', lambda self: next(computer_player_moves))
    monkeypatch.setattr('src.play.play.play_again', lambda: next(mocked_play_again_values))

    game_type = GameType.COMPUTER
    game_difficulty = GameDifficulty.EASY
    player_names = ('Ann', 'Bob')
    character = Character.X
    game_setup = GameSetup(game_type, game_difficulty, player_names, character)

    stats = play(create_empty_board(), game_setup)

    assert '>>> Ann won!' in capsys.readouterr().out
    assert stats.get_winner_stats().get_hero() == ('Ann', 1)
    assert stats.get_winner_stats().get_enemy() == ('Bob', 0)

def test_hero_draws_against_hard_computer_and_quits(monkeypatch, capsys):
    human_player_moves = iter('ABGFI')
    computer_player_moves = iter('ECDH')
    mocked_play_again_values = iter([False])

    monkeypatch.setattr('src.play.play.getLetter', lambda prompt='': next(human_player_moves))
    monkeypatch.setattr('src.ml.ComputerPlayer.ComputerPlayer.get_smart_key', lambda self: next(computer_player_moves))
    monkeypatch.setattr('src.play.play.play_again', lambda: next(mocked_play_again_values))

    game_type = GameType.COMPUTER
    game_difficulty = GameDifficulty.HARD
    player_names = ('Ann', 'Bob')
    character = Character.X
    game_setup = GameSetup(game_type, game_difficulty, player_names, character)

    stats = play(create_empty_board(), game_setup)

    assert '>>> Draw!' in capsys.readouterr().out
    assert stats.get_winner_stats().get_draws() == 1
    assert stats.get_winner_stats().get_hero() == ('Ann', 0)
    assert stats.get_winner_stats().get_enemy() == ('Bob', 0)

def test_hero_picks_key_twice_to_display_invalid_move_message_then_wins_and_quits(monkeypatch, capsys):
    human_player_moves = iter('AABC')
    computer_player_moves = iter('ED')
    mocked_play_again_values = iter([False])

    monkeypatch.setattr('src.play.play.getLetter', lambda prompt='': next(human_player_moves))
    monkeypatch.setattr('src.ml.ComputerPlayer.ComputerPlayer.get_smart_key', lambda self: next(computer_player_moves))
    monkeypatch.setattr('src.play.play.play_again', lambda: next(mocked_play_again_values))

    game_type = GameType.COMPUTER
    game_difficulty = GameDifficulty.HARD
    player_names = ('Ann', 'Bob')
    character = Character.X
    game_setup = GameSetup(game_type, game_difficulty, player_names, character)

    stats = play(create_empty_board(), game_setup)

    assert 'Invalid move: A' in capsys.readouterr().out
    assert stats.get_winner_stats().get_hero() == ('Ann', 1)
    assert stats.get_winner_stats().get_enemy() == ('Bob', 0)
