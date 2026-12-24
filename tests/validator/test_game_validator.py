from src.data.Board import Board
from src.data.Player import Player
from src.enum.Character import Character
from src.enum.PlayerType import PlayerType
from src.validator.GameValidator import GameValidator


class TestEndGameValidator:

    def test_no_winner(self):
        board = Board({
            'A': 'X',
            'B': 'X',
            'C': '',
            'D': '',
            'E': '',
            'F': 'O',
            'G': '',
            'H': '',
            'I': ''
        })
        hero = Player(PlayerType.HUMAN, 'Player 1', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)
        game_validator = GameValidator(board, hero, enemy)

        is_end_of_game = game_validator.is_end_of_game()
        winner = game_validator.retrieve_winner()
        assert is_end_of_game == False
        assert winner is None

    def test_horizontal_winner(self):
        board = Board({
            'A': 'X',
            'B': 'X',
            'C': 'X',
            'D': '',
            'E': '',
            'F': 'O',
            'G': '',
            'H': '',
            'I': 'O'
        })
        hero = Player(PlayerType.HUMAN, 'Player 1', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)
        game_validator = GameValidator(board, hero, enemy)

        is_end_of_game = game_validator.is_end_of_game()
        winner = game_validator.retrieve_winner()
        assert isinstance(winner, Player)
        assert is_end_of_game == True
        assert winner is hero

    def test_vertical_winner(self):
        board = Board({
            'A': 'X',
            'B': 'O',
            'C': 'O',
            'D': 'X',
            'E': '',
            'F': '',
            'G': 'X',
            'H': '',
            'I': ''
        })
        hero = Player(PlayerType.HUMAN, 'Player 1', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)
        game_validator = GameValidator(board, hero, enemy)

        is_end_of_game = game_validator.is_end_of_game()
        winner = game_validator.retrieve_winner()
        assert isinstance(winner, Player)
        assert is_end_of_game == True
        assert winner is hero

    def test_diagonal_winner(self):
        board = Board({
            'A': 'X',
            'B': '',
            'C': '',
            'D': '',
            'E': 'X',
            'F': '',
            'G': '',
            'H': '',
            'I': 'X'
        })
        hero = Player(PlayerType.HUMAN, 'Player 1', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)
        game_validator = GameValidator(board, hero, enemy)

        is_end_of_game = game_validator.is_end_of_game()
        winner = game_validator.retrieve_winner()
        assert isinstance(winner, Player)
        assert is_end_of_game == True
        assert winner is hero

    def test_end_of_game_because_of_no_space(self):
        board = Board({
            'A': 'O',
            'B': 'X',
            'C': 'O',
            'D': 'O',
            'E': 'X',
            'F': 'X',
            'G': 'X',
            'H': 'O',
            'I': 'X'
        })
        hero = Player(PlayerType.HUMAN, 'Player 1', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)
        game_validator = GameValidator(board, hero, enemy)

        is_end_of_game = game_validator.is_end_of_game()
        winner = game_validator.retrieve_winner()
        assert is_end_of_game == True
        assert winner is None

    def test_end_of_game_because_of_no_space_false(self):
        board = Board({
            'A': 'O',
            'B': 'O',
            'C': 'X',
            'D': 'X',
            'E': 'O',
            'F': 'X',
            'G': 'X',
            'H': 'X',
            'I': ''
        })
        hero = Player(PlayerType.HUMAN, 'Player 1', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)
        game_validator = GameValidator(board, hero, enemy)

        is_end_of_game = game_validator.is_end_of_game()
        winner = game_validator.retrieve_winner()
        assert is_end_of_game == False
        assert winner is None

    def test_computer_wins(self):
        board = Board({
            'A': 'X',
            'B': 'O',
            'C': 'X',
            'D': '',
            'E': 'O',
            'F': 'X',
            'G': '',
            'H': 'O',
            'I': 'X'
        })
        hero = Player(PlayerType.HUMAN, 'Player 1', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)
        game_validator = GameValidator(board, hero, enemy)

        is_end_of_game = game_validator.is_end_of_game()
        winner = game_validator.retrieve_winner()
        assert is_end_of_game == True
        assert winner is enemy


    def test_human_player_2_wins(self):
        board = Board({
            'A': 'X',
            'B': 'X',
            'C': 'O',
            'D': '',
            'E': 'X',
            'F': 'O',
            'G': '',
            'H': '',
            'I': 'O'
        })
        hero = Player(PlayerType.HUMAN, 'Player 1', Character.X)
        player2 = Player(PlayerType.HUMAN, 'Player 2', Character.O)
        game_validator = GameValidator(board, hero, player2)

        is_end_of_game = game_validator.is_end_of_game()
        winner = game_validator.retrieve_winner()
        assert is_end_of_game == True
        assert winner is player2
