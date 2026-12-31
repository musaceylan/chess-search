import unittest

import chess
from main import PUZZLE, search


class SearchTests(unittest.TestCase):
    def test_mate_and_budget_for_both_colors(self):
        board = chess.Board(PUZZLE)
        for position in (board, board.mirror()):
            old = position.fen()
            moves = search(position, 500)
            self.assertEqual(old, position.fen())
            self.assertEqual(sum(node.visits for _, node in moves), 500)
            move, node = moves[0]
            position.push(move)
            self.assertTrue(position.is_checkmate())
            self.assertEqual(node.value, -1.)

    def test_reject_finished_game(self):
        with self.assertRaises(ValueError):
            search(chess.Board("7k/6Q1/6K1/8/8/8/8/8 b - - 0 1"), 1)


if __name__ == "__main__":
    unittest.main()
