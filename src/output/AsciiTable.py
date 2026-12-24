from src.data.WinnerStatistics import WinnerStatistics


class AsciiTable:

    DEFAULT_CELL_LENGTH = 12

    def __init__(self, winner_stats: WinnerStatistics) -> None:
        self.winner_stats = winner_stats

    def get_ascii_table(self) -> str:

        hero_name, hero_wins = self.winner_stats.get_hero()
        enemy_name, enemy_wins = self.winner_stats.get_enemy()
        draws = self.winner_stats.get_draws()

        cell_length_for_column_name = self.get_cell_length_for_column_name()
        cell_length_for_column_wins = self.get_cell_length_for_column_wins()

        seperator_lines = f"+{''.ljust(cell_length_for_column_name, '-')}+{''.ljust(cell_length_for_column_wins, '-')}+\n"
        header_row = f"| Name{''.ljust(cell_length_for_column_name - 5, ' ')}| Wins{''.ljust(cell_length_for_column_wins - 5, ' ')}|\n"
        hero_row =  f"| {hero_name}{''.ljust(cell_length_for_column_name - (len(hero_name) + 2), ' ')} | {hero_wins}{''.ljust(cell_length_for_column_wins - (len(str(hero_wins)) + 2), ' ')} |\n"
        enemy_row = f"| {enemy_name}{''.ljust(cell_length_for_column_name - (len(enemy_name) + 2), ' ')} | {enemy_wins}{''.ljust(cell_length_for_column_wins - (len(str(enemy_wins)) + 2), ' ')} |\n"
        extra_rows = f"| Draw{''.ljust(cell_length_for_column_name - 5, ' ')}| {draws}{''.ljust(cell_length_for_column_wins - (len(str(draws)) + 2), ' ')} |\n"

        return seperator_lines + header_row + seperator_lines + hero_row + enemy_row + seperator_lines + extra_rows + seperator_lines

    def get_cell_length_for_column_name(self) -> int:

        hero_name, hero_wins = self.winner_stats.get_hero()
        enemy_name, enemy_wins = self.winner_stats.get_enemy()

        longest_name = max(hero_name, enemy_name, key=len)

        # Add 2 for indentation.
        cell_length = len(longest_name) + 2

        cell_length_for_column_name = self.DEFAULT_CELL_LENGTH if cell_length < self.DEFAULT_CELL_LENGTH else cell_length
        return cell_length_for_column_name

    def get_cell_length_for_column_wins(self) -> int:

        hero_name, hero_wins = self.winner_stats.get_hero()
        enemy_name, enemy_wins = self.winner_stats.get_enemy()

        greatest_win = max(hero_wins, enemy_wins)
        greatest_win_str = str(greatest_win)

        # Add 2 for indentation.
        cell_length = len(greatest_win_str) + 2

        cell_length_for_column_wins = self.DEFAULT_CELL_LENGTH if cell_length < self.DEFAULT_CELL_LENGTH else cell_length
        return cell_length_for_column_wins