from src.data.Player import Player
from src.data.WinnerStatistics import WinnerStatistics


class GameStatistics:
    """
        The GameStatistics acts as a Proxy for the WinnerStatistics class.
        The WinnerStatistics does not have access to the hero and enemy object; it only knows their names and win count.
        The WinnerStatistics can be seen as a DTO.

        The GameStatistics is used for interacting with the client, which is play().
    """
    def __init__(self, hero: Player, enemy: Player):
        self.hero: Player = hero
        self.enemy: Player = enemy
        self.winner_stats = WinnerStatistics(
            hero_name=hero.get_name(),
            hero_wins=0,
            enemy_name=enemy.get_name(),
            enemy_wins=0,
            draws=0,
        )

    def register_winner(self, winner: Player):
        hero_name, hero_wins = self.winner_stats.get_hero()
        enemy_name, enemy_wins = self.winner_stats.get_enemy()
        draws = self.winner_stats.get_draws()

        if winner.get_name() == hero_name:
            hero_wins += 1

        if winner.get_name() == enemy_name:
            enemy_wins += 1

        self.winner_stats = WinnerStatistics(
            hero_name=hero_name,
            hero_wins=hero_wins,
            enemy_name=enemy_name,
            enemy_wins=enemy_wins,
            draws=draws,
        )

    def register_draw(self):
        hero_name, hero_wins = self.winner_stats.get_hero()
        enemy_name, enemy_wins = self.winner_stats.get_enemy()
        draws = self.winner_stats.get_draws()

        self.winner_stats = WinnerStatistics(
            hero_name=hero_name,
            hero_wins=hero_wins,
            enemy_name=enemy_name,
            enemy_wins=enemy_wins,
            draws=draws + 1,
        )

    def get_winner_stats(self) -> WinnerStatistics:
        return self.winner_stats
