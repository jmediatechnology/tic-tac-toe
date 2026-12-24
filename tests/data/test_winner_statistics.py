from src.data.WinnerStatistics import WinnerStatistics


class TestWinnerStatistics:
    def test_winner_statistics(self):

        winner_statistics = WinnerStatistics(
            hero_name='Player 1',
            hero_wins=2,
            enemy_name='Computer',
            enemy_wins=0,
            draws=0
        )

        assert winner_statistics.get_hero() == ('Player 1', 2)
        assert winner_statistics.get_enemy() == ('Computer', 0)
        assert winner_statistics.get_draws() == 0
