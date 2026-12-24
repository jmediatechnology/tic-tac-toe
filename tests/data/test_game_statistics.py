from src.data.GameStatistics import GameStatistics
from src.data.Player import Player
from src.enum.Character import Character
from src.enum.PlayerType import PlayerType

class TestGameStatistics:
    def test_game_statistics(self):
        player = Player(PlayerType.HUMAN, 'Player 1', Character.X)
        enemy = Player(PlayerType.COMPUTER, 'Computer', Character.O)

        game_statistics = GameStatistics(player, enemy)
        game_statistics.register_winner(player)
        game_statistics.register_winner(player)
        game_statistics.register_winner(enemy)
        game_statistics.register_winner(enemy)
        game_statistics.register_draw()

        assert game_statistics.get_winner_stats().get_hero() == ('Player 1', 2)
        assert game_statistics.get_winner_stats().get_enemy() == ('Computer', 2)
        assert game_statistics.get_winner_stats().get_draws() == 1
