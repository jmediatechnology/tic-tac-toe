from src.data.Board import Board
from src.data.Player import Player
from src.enum.Character import Character
from src.enum.PlayerType import PlayerType
from src.ml.ComputerPlayer import ComputerPlayer


class TestComputerPlayer:
    def test_one_step_prior_to_victory(self):
        # Computer can win by win_keys 'CEG'.
        board = Board({
            'A': 'X',
            'B': 'X',
            'C': 'O',
            'D': '',
            'E': 'O',
            'F': '',
            'G': '',
            'H': '',
            'I': 'X'
        })
        hero = Player(PlayerType.HUMAN, 'Hero', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)

        # The turn is on Computer.
        computer_player = ComputerPlayer(board, enemy, hero)
        key = computer_player.get_smart_key()
        assert key == 'G'

    def test_two_steps_prior_to_victory(self):
        # Moves order: Hero: A, Computer: C, Hero: B (dump move, to test an evenly matched scenario).
        # Computer can win by win_keys 'CFI' and 'CEG'.
        board = Board({
            'A': 'X',
            'B': 'X',
            'C': 'O',
            'D': '',
            'E': '',
            'F': '',
            'G': '',
            'H': '',
            'I': ''
        })
        hero = Player(PlayerType.HUMAN, 'Hero', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)

        # The turn is on Computer.
        computer_player = ComputerPlayer(board, enemy, hero)
        key = computer_player.get_smart_key()

        # The key is 'F' because 'CFI' is the first possible winning key.
        assert  key == 'F'

    def test_three_steps_prior_to_victory(self):
        # Hero sets key 'A' and has the upper-hand.
        # Hero can win in all possible combinations (at this point).
        # Computer can never win by win_keys 'ABC', 'AEI' and 'ADG'.
        board = Board({
            'A': 'X',
            'B': '',
            'C': '',
            'D': '',
            'E': '',
            'F': '',
            'G': '',
            'H': '',
            'I': ''
        })
        hero = Player(PlayerType.HUMAN, 'Hero', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)

        # The turn is on Computer.
        computer_player = ComputerPlayer(board, enemy, hero)
        key = computer_player.get_smart_key()

        # The key is 'E' because it hampers the other player the best.
        # The key 'E' is part in 4 winning combinations: 'DEF', 'BEH', 'AEI', 'CEG'.
        # Other keys are only in 3 winning combinations.
        assert key == 'E'

    def test_empty_board(self):
        board = Board({
            'A': '',
            'B': '',
            'C': '',
            'D': '',
            'E': '',
            'F': '',
            'G': '',
            'H': '',
            'I': ''
        })
        hero = Player(PlayerType.HUMAN, 'Hero', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)

        # The turn is on Computer.
        computer_player = ComputerPlayer(board, enemy, hero)
        key = computer_player.get_smart_key()

        # We get a random key that lives in the board's valid keys.
        assert key in board.valid_keys

    def test_hamper_victory_board(self):
        board = Board({
            'A': 'X',
            'B': 'X',
            'C': '',
            'D': '',
            'E': 'O',
            'F': '',
            'G': '',
            'H': '',
            'I': ''
        })
        hero = Player(PlayerType.HUMAN, 'Hero', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)

        # The turn is on Computer.
        computer_player = ComputerPlayer(board, enemy, hero)
        key = computer_player.get_smart_key()

        # The key is 'C' because it prevents the Hero from winning.
        assert key == 'C'

    def test_final_stretch_board_BEH(self):
        # Hero can only win by key 'BEH'.
        board = Board({
            'A': 'O',
            'B': 'X',
            'C': 'X',
            'D': 'X',
            'E': 'X',
            'F': 'O',
            'G': 'O',
            'H': '',
            'I': ''
        })
        hero = Player(PlayerType.HUMAN, 'Hero', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)

        # The turn is on Computer.
        computer_player = ComputerPlayer(board, enemy, hero)
        key = computer_player.get_smart_key()

        # The key is 'H' because it prevents the Hero from winning.
        assert key == 'H'

    def test_final_stretch_board_CFI(self):
        # Hero can only win by key 'CFI'.
        board = Board({
            'A': 'X',
            'B': 'O',
            'C': 'X',
            'D': 'O',
            'E': 'O',
            'F': 'X',
            'G': '',
            'H': 'X',
            'I': ''
        })
        hero = Player(PlayerType.HUMAN, 'Hero', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)

        # The turn is on Computer.
        computer_player = ComputerPlayer(board, enemy, hero)
        key = computer_player.get_smart_key()

        # The key is 'I' because it prevents the Hero from winning.
        assert key == 'I'

    def test_computer_hampers_hero_when_computer_moved_first(self):
        # Computer started the first move on B here
        board = Board({
            'A': 'X',
            'B': 'O',
            'C': '',
            'D': '',
            'E': 'X',
            'F': '',
            'G': '',
            'H': 'O',
            'I': ''
        })
        hero = Player(PlayerType.HUMAN, 'Hero', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)

        # The turn is on Computer.
        computer_player = ComputerPlayer(board, enemy, hero)
        key = computer_player.get_smart_key()

        # The key is 'I' because it prevents the Hero from winning.
        assert key == 'I'

    def test_computer_acts_deterministic_in_a_double_threat(self):
        """
            In this test the Human player creates a double threat.
            Computer player acts deterministic by blocking only one threat.
            Hero ordered moves    : A F H (blocks BEH) G (blocks CEG + double threats D & I)                     D (win)
            Computer ordered moves:  E B              C                                      I (can block only 1)
        """
        board = Board({
            'A': 'X',
            'B': 'O',
            'C': 'O',
            'D': '',
            'E': 'O',
            'F': 'X',
            'G': 'X',
            'H': 'X',
            'I': ''
        })
        hero = Player(PlayerType.HUMAN, 'Hero', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)

        # The turn is on Computer.
        computer_player = ComputerPlayer(board, enemy, hero)
        key = computer_player.get_smart_key()

        # The key is 'I' because it prevents the Hero from winning.
        assert key == 'I'

    def test_stalemate_board(self):
        # Both Computer and Hero can't win anymore.
        board = Board({
            'A': 'X',
            'B': 'X',
            'C': 'O',
            'D': 'O',
            'E': 'O',
            'F': 'X',
            'G': 'X',
            'H': '',
            'I': ''
        })
        hero = Player(PlayerType.HUMAN, 'Hero', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)

        # The turn is on Computer.
        computer_player = ComputerPlayer(board, enemy, hero)
        key = computer_player.get_smart_key()

        # The key is either 'H' or 'I' because those are the remaining keys.
        assert key in 'HI'

    def test_first_available_key_raises_for_full_line(self):
        board = Board({
            'A': 'X',
            'B': 'O',
            'C': 'X',
            'D': '',
            'E': '',
            'F': '',
            'G': '',
            'H': '',
            'I': ''
        })
        hero = Player(PlayerType.HUMAN, 'Hero', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)

        computer_player = ComputerPlayer(board, enemy, hero)
        key = computer_player.get_smart_key()

        assert key in 'ABCDEFGHI'