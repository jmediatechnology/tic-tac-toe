from functools import reduce
from typing import Dict, Tuple

from src.data.Board import Board
from src.data.Player import Player


class ComputerPlayer:
    all_possible_winning_combinations = [
        # horizontal
        'ABC',
        'DEF',
        'GHI',
        # vertical
        'ADG',
        'BEH',
        'CFI',
        # diagonal
        'AEI',
        'CEG',
    ]

    def __init__(self, board: Board, player: Player, other_player: Player) -> None:
        self.board = board
        self.player = player
        self.other_player = other_player

    def get_smart_key(self) -> str:
        _path_to_victory = self._path_to_victory()
        return _path_to_victory

    def _path_to_victory(self) -> str:
        winning_combinations_for_current_player = self._get_winning_combinations_with_positive_score(self.player)
        winning_combinations_for_other_player = self._get_winning_combinations_with_positive_score(self.other_player)

        if len(winning_combinations_for_current_player) == 0:
            winning_combinations_for_current_player = self._get_winning_combinations_with_score_zero()

        if len(winning_combinations_for_other_player) == 0:
            winning_combinations_for_other_player = self._get_winning_combinations_with_score_zero()

        possible_winning_combinations_for_current_player = self._get_possible_winning_combinations(
            winning_combinations_for_current_player,
            winning_combinations_for_other_player
        )

        possible_winning_combinations_for_other_player = self._get_possible_winning_combinations(
            winning_combinations_for_other_player,
            winning_combinations_for_current_player
        )

        highest_win_key_for_current_player, highest_score_for_current_player = self._get_highest_win_key_and_score(possible_winning_combinations_for_current_player)
        highest_win_key_for_other_player, highest_score_for_other_player = self._get_highest_win_key_and_score(possible_winning_combinations_for_other_player)

        # can win, pick win key.
        path_to_victory = self._build_path_to_victory(highest_win_key_for_current_player)
        if len(path_to_victory) == 1:
            return path_to_victory[0]

        # can't win, players are evenly matched.
        if highest_score_for_current_player == highest_score_for_other_player:
            if len(path_to_victory) == 2:
                return path_to_victory[0]

        # can't win, other player has the upper-hand, hamper his/her victory.
        if highest_score_for_current_player < highest_score_for_other_player:

            key: str = ''

            # deal with real threat immediately
            if highest_score_for_other_player == 2:
                key = self._get_first_available_key_by_win_key(highest_win_key_for_other_player)

            if key == '':
                key = self._get_key_to_hamper_victory_for_other_player(
                    possible_winning_combinations_for_current_player,
                    winning_combinations_for_other_player
                )

            if key != '':
                return key

        return self.board.get_random_key()


    def _get_winning_combinations_with_positive_score(self, player: Player) -> Dict[str, int]:
        populated_characters = self.board.get_populated_keys_by_character(player.get_character().value)
        def score_reducer(accumulator: Dict[str, int], win_key: str):
            score = 0
            for character in populated_characters:
                if character in win_key:
                    score += 1

            accumulator[win_key] = score
            return accumulator

        all_winning_combinations_with_score = reduce(score_reducer, self.all_possible_winning_combinations, {})

        def has_score_with_positive_number(item: tuple[str, int]) -> bool:
            win_key, score = item
            if score >= 1:
                return True
            return False

        return dict(
            filter(has_score_with_positive_number, all_winning_combinations_with_score.items())
        )

    def _get_possible_winning_combinations(self, current_player_combi: Dict[str, int], other_player_combi: Dict[str, int]) -> Dict[str, int]:
        possible_winning_combinations = {}
        for win_key, player_score in current_player_combi.items():
            if win_key not in other_player_combi:
                possible_winning_combinations[win_key] = player_score
                continue
            if win_key in other_player_combi:
                other_score = other_player_combi[win_key]
                if other_score == 0:
                    possible_winning_combinations[win_key] = player_score

        return possible_winning_combinations

    def _get_winning_combinations_with_score_zero(self) -> Dict[str, int]:
        def score_reducer(accumulator: Dict[str, int], win_key: str):
            score = 0
            accumulator[win_key] = score
            return accumulator

        return reduce(score_reducer, self.all_possible_winning_combinations, {})

    def _get_highest_win_key_and_score(self, winning_combination: Dict[str, int]) -> Tuple[str, int]:
        highest_win_key: str = ''
        highest_score: int = 0
        for combination in winning_combination.items():
            win_key, score = combination
            # Just pick the first highest score for now.
            if score > highest_score:
                highest_score = score
                highest_win_key = win_key

        return highest_win_key, highest_score

    def _get_key_to_hamper_victory_for_other_player(self, possible_winning_combinations_for_current_player: Dict[str, int], winning_combinations_for_other_player: Dict[str, int]) -> str:

        def highest_scoring_key_reducer(accumulator: tuple[str, int], item: tuple[str, int]):
            previous_key, previous_score = accumulator
            key, score = item
            if score > previous_score:
                return key, score
            return accumulator

        # Prevent other player to win when he/she needs only needs to set one key.
        other_player_highest_winning_key, other_player_highest_score = reduce(highest_scoring_key_reducer, winning_combinations_for_other_player.items(), ('', 0))

        # Other player wins next round
        if other_player_highest_score == 2:
            path_to_victory_for_other_player = self._build_path_to_victory(other_player_highest_winning_key)
            return path_to_victory_for_other_player

        # Sum for every character the winning possibilities for the other player.
        character_score = {}
        for winning_key, score in winning_combinations_for_other_player.items():
            for character in winning_key:
                for key_current_user, score_current_player in possible_winning_combinations_for_current_player.items():
                    for character_current_user in key_current_user:
                        if character_current_user == character:
                            if character_current_user not in character_score:
                                character_score[character_current_user] = 0
                            character_score[character_current_user] += 1

        # Get max character score tuple
        key, score = reduce(highest_scoring_key_reducer, character_score.items(), ('', 0))
        return key

    def _get_first_available_key_by_win_key(self, win_key: str) -> str:
        available_keys: str = self.board.get_available_keys_as_string()
        for key in available_keys:
            if key in win_key:
                return key
        # At this point, key is always found, because:
        # - no invocation on this method occurs when Board has no available keys.
        # - win_key is always an available key.
        # - win_key is indirectly fetched from primary source (the board).
        # - available_keys is indirectly fetched from the same primary source (the board).
        raise ValueError(f'No free square in line {win_key}')  # pragma: no cover

    def _build_path_to_victory(self, highest_win_key_for_current_player: str) -> str:
        path_to_victory: str = ''
        available_keys: str = self.board.get_available_keys_as_string()
        available_keys_length: int = len(available_keys)
        if highest_win_key_for_current_player != '' and available_keys_length > 0:
            for key in available_keys:
                if key in highest_win_key_for_current_player:
                    path_to_victory  += key

        return path_to_victory
