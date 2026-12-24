
from src.data.WinnerStatistics import WinnerStatistics
from src.output.AsciiTable import AsciiTable


class TestGrid:
    def test_ascii_table(self):
        input_hero_name = 'Hero'
        input_hero_wins = 2
        input_enemy_input_name = 'Computer'
        input_enemy_input_wins = 0
        input_draws = 1

        winner_stats = WinnerStatistics(input_hero_name, input_hero_wins, input_enemy_input_name, input_enemy_input_wins, input_draws)

        seperator_lines = "+------------+------------+\n"
        header_row =      "| Name       | Wins       |\n"
        hero_row =        "| Hero       | 2          |\n"
        enemy_row =       "| Computer   | 0          |\n"
        extra_rows =      "| Draw       | 1          |\n"

        expected = seperator_lines + header_row + seperator_lines + hero_row + enemy_row + seperator_lines + extra_rows + seperator_lines

        ascii_table = AsciiTable(winner_stats)

        assert ascii_table.get_ascii_table() == expected

    def test_long_hero_name(self):

        input_hero_name = 'Hero-has-an-unusual-long-name-for-the-sake-of-testing'
        input_hero_wins = 2
        input_enemy_input_name = 'Computer'
        input_enemy_input_wins = 0
        input_draws = 1

        winner_stats = WinnerStatistics(input_hero_name, input_hero_wins, input_enemy_input_name, input_enemy_input_wins, input_draws)

        seperator_lines = "+-------------------------------------------------------+------------+\n"
        header_row =      "| Name                                                  | Wins       |\n"
        hero_row =        "| Hero-has-an-unusual-long-name-for-the-sake-of-testing | 2          |\n"
        enemy_row =       "| Computer                                              | 0          |\n"
        extra_rows =      "| Draw                                                  | 1          |\n"

        expected = seperator_lines + header_row + seperator_lines + hero_row + enemy_row + seperator_lines + extra_rows + seperator_lines

        ascii_table = AsciiTable(winner_stats)

        assert ascii_table.get_ascii_table() == expected

    def test_big_win_number(self):

        input_hero_name = 'Hero'
        input_hero_wins = 20000
        input_enemy_input_name = 'Computer'
        input_enemy_input_wins = 100
        input_draws = 1

        winner_stats = WinnerStatistics(input_hero_name, input_hero_wins, input_enemy_input_name, input_enemy_input_wins, input_draws)

        seperator_lines = "+------------+------------+\n"
        header_row =      "| Name       | Wins       |\n"
        hero_row =        "| Hero       | 20000      |\n"
        enemy_row =       "| Computer   | 100        |\n"
        extra_rows =      "| Draw       | 1          |\n"

        expected = seperator_lines + header_row + seperator_lines + hero_row + enemy_row + seperator_lines + extra_rows + seperator_lines

        ascii_table = AsciiTable(winner_stats)

        assert ascii_table.get_ascii_table() == expected

    def test_very_big_win_number(self):

        input_hero_name = 'Hero'
        input_hero_wins = 500000000000000000
        input_enemy_input_name = 'Computer'
        input_enemy_input_wins = 100
        input_draws = 1

        winner_stats = WinnerStatistics(input_hero_name, input_hero_wins, input_enemy_input_name, input_enemy_input_wins, input_draws)

        seperator_lines = "+------------+--------------------+\n"
        header_row =      "| Name       | Wins               |\n"
        hero_row =        "| Hero       | 500000000000000000 |\n"
        enemy_row =       "| Computer   | 100                |\n"
        extra_rows =      "| Draw       | 1                  |\n"

        expected = seperator_lines + header_row + seperator_lines + hero_row + enemy_row + seperator_lines + extra_rows + seperator_lines

        ascii_table = AsciiTable(winner_stats)

        assert ascii_table.get_ascii_table() == expected

    def test_cell_length_name(self):

        input_hero_name = 'Hero-has-an-unusual-long-name-for-the-sake-of-testing'
        input_hero_wins = 2
        input_enemy_input_name = 'Computer'
        input_enemy_input_wins = 0
        input_draws = 1

        winner_stats = WinnerStatistics(input_hero_name, input_hero_wins, input_enemy_input_name, input_enemy_input_wins, input_draws)

        # expected = 53 + 2 (two chars for indentation).
        expected_cell_length_for_column_name = len(input_hero_name) + 2
        expected_cell_length_for_column_wins = AsciiTable.DEFAULT_CELL_LENGTH

        ascii_table = AsciiTable(winner_stats)

        assert expected_cell_length_for_column_name == ascii_table.get_cell_length_for_column_name()
        assert expected_cell_length_for_column_wins == ascii_table.get_cell_length_for_column_wins()