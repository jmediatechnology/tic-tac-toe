from typing import Tuple

class WinnerStatistics:
    def __init__(self, hero_name: str, hero_wins: int, enemy_name: str, enemy_wins: int, draws: int) -> None:
        self.hero = (hero_name, hero_wins)
        self.enemy = (enemy_name, enemy_wins)
        self.draws = draws

    def get_hero(self) -> Tuple[str, int]:
        hero_name, hero_wins = self.hero
        return hero_name, hero_wins

    def get_enemy(self) -> Tuple[str, int]:
        enemy_name, enemy_wins = self.enemy
        return enemy_name, enemy_wins

    def get_draws(self) -> int:
        return self.draws
