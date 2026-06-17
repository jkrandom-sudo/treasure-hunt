"""Tests for Treasure Hunt core."""
import os
import random
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import treasure_hunt as core


class TestBoard(unittest.TestCase):
    def test_config_default(self):
        self.assertEqual(core.config("bad"), core.config("normal"))

    def test_make_board_shape(self):
        board = core.make_board("easy", random.Random(0))
        self.assertEqual(board["size"], 5)
        self.assertEqual(board["player"], (0, 0))
        self.assertEqual(len(board["traps"]), 3)
        self.assertNotIn(board["treasure"], board["traps"])

    def test_distance(self):
        self.assertEqual(core.distance((0, 0), (3, 4)), 7)

    def test_in_bounds(self):
        self.assertTrue(core.in_bounds((0, 0), 5))
        self.assertFalse(core.in_bounds((-1, 0), 5))
        self.assertFalse(core.in_bounds((5, 0), 5))


class TestMovement(unittest.TestCase):
    def _board(self):
        return {"size": 3, "start": (0, 0), "player": (0, 0),
                "treasure": (0, 2), "traps": {(1, 0)}, "visited": {(0, 0)}}

    def test_normalize_move(self):
        self.assertEqual(core.normalize_move("right"), (0, 1))
        self.assertEqual(core.normalize_move("左"), (0, -1))
        self.assertIsNone(core.normalize_move("bad"))

    def test_move_invalid(self):
        board = self._board()
        status, pos = core.move_player(board, "bad")
        self.assertEqual(status, "invalid")
        self.assertEqual(pos, (0, 0))

    def test_move_wall(self):
        board = self._board()
        status, pos = core.move_player(board, "a")
        self.assertEqual(status, "wall")
        self.assertEqual(pos, (0, 0))

    def test_move_moved(self):
        board = self._board()
        status, pos = core.move_player(board, "r")
        self.assertEqual(status, "moved")
        self.assertEqual(pos, (0, 1))
        self.assertIn((0, 1), board["visited"])

    def test_move_treasure(self):
        board = self._board()
        core.move_player(board, "r")
        status, pos = core.move_player(board, "r")
        self.assertEqual(status, "treasure")
        self.assertEqual(pos, (0, 2))

    def test_move_trap(self):
        board = self._board()
        status, pos = core.move_player(board, "s")
        self.assertEqual(status, "trap")
        self.assertEqual(pos, (1, 0))


class TestHintRenderScore(unittest.TestCase):
    def test_hint_values(self):
        board = {"size": 5, "player": (0, 0), "treasure": (0, 0), "traps": set(), "visited": set()}
        self.assertEqual(core.hint(board), "found")
        board["treasure"] = (1, 1)
        self.assertEqual(core.hint(board), "hot")
        board["treasure"] = (3, 2)
        self.assertEqual(core.hint(board), "warm")
        board["treasure"] = (4, 4)
        self.assertEqual(core.hint(board), "cold")

    def test_render_hidden(self):
        board = {"size": 2, "player": (0, 0), "treasure": (1, 1),
                 "traps": {(0, 1)}, "visited": {(0, 0)}}
        text = core.render(board)
        self.assertIn("P", text)
        self.assertNotIn("T", text)
        self.assertNotIn("X", text)

    def test_render_reveal(self):
        board = {"size": 2, "player": (0, 0), "treasure": (1, 1),
                 "traps": {(0, 1)}, "visited": {(0, 0)}}
        text = core.render(board, True)
        self.assertIn("T", text)
        self.assertIn("X", text)

    def test_score_for(self):
        self.assertEqual(core.score_for("easy", 3), 80)
        self.assertEqual(core.score_for("normal", 3), 160)
        self.assertEqual(core.score_for("hard", 3), 240)
        self.assertEqual(core.score_for("easy", 3, False), 0)


if __name__ == "__main__":
    unittest.main()
