from __future__ import annotations

import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import trivia
from modules.country_data import load_country_capital_data
from modules.game_functions import (
    GameMode,
    check_capital_answer,
    check_country_answer,
    is_back_command,
    select_category,
    shuffle_pack,
)
from modules.player_data import Player, Scoreboard


class CountryTriviaCliTests(unittest.TestCase):
    def test_load_country_capital_data_independent_of_cwd(self) -> None:
        original_cwd = Path.cwd()
        with tempfile.TemporaryDirectory() as tmpdir:
            try:
                os.chdir(tmpdir)
                data = load_country_capital_data()
            finally:
                os.chdir(original_cwd)

        self.assertGreater(len(data), 100)
        self.assertIn(("Dominica", "Roseau"), data)

    def test_shuffle_pack_preserves_input_and_rejects_empty(self) -> None:
        sample = [("Dominica", "Roseau"), ("Japan", "Tokyo"), ("France", "Paris")]
        shuffled = shuffle_pack(sample)
        self.assertEqual(sorted(shuffled), sorted(sample))
        self.assertIsNot(shuffled, sample)
        with self.assertRaises(ValueError):
            shuffle_pack([])

    def test_game_helpers_and_answers(self) -> None:
        self.assertTrue(is_back_command("0"))
        self.assertTrue(is_back_command(" 0 "))
        self.assertFalse(is_back_command("1"))
        self.assertTrue(check_capital_answer("Roseau", "Dominica", "Roseau"))
        self.assertFalse(check_capital_answer("Kingston", "Dominica", "Roseau"))
        self.assertTrue(check_country_answer("Dominica", "Dominica", "Roseau"))
        self.assertFalse(check_country_answer("Jamaica", "Dominica", "Roseau"))

    def test_select_category_returns_enum_or_none(self) -> None:
        with patch("builtins.input", return_value="1"):
            self.assertIs(select_category(), GameMode.CAPITALS)
        with patch("builtins.input", return_value="2"):
            self.assertIs(select_category(), GameMode.COUNTRIES)
        with patch("builtins.input", return_value="9"):
            self.assertIsNone(select_category())

    def test_scoreboard_tracks_scores(self) -> None:
        board = Scoreboard()
        board.add_player("alice", Player(name="alice", score=2))
        board.add_player("bob", Player(name="bob", score=3))
        board.add_score("alice", 4)
        self.assertEqual(board.get_player_score("alice"), 6)
        self.assertEqual(board.get_total_score(), 9)

    def test_main_handles_keyboard_interrupt_and_eof_gracefully(self) -> None:
        with patch("builtins.input", side_effect=KeyboardInterrupt):
            trivia.main()
        with patch("builtins.input", side_effect=EOFError):
            trivia.main()


if __name__ == "__main__":
    unittest.main()
