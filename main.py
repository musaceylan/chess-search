"""Chess MCTS with uniform priors and a simple material evaluation."""
import argparse
from dataclasses import dataclass, field
from math import sqrt, tanh

import chess

PUZZLE = "7k/5Q2/6K1/8/8/8/8/8 w - - 0 1"


@dataclass
class Node:
    visits: int = 0
    total: float = 0.
    children: dict = field(default_factory=dict)

    @property
    def value(self):
        # Every value is from the perspective of the player about to move.
        return self.total / self.visits if self.visits else 0.

    def select(self):
        prior = 1 / len(self.children)

        def score(move):
            child = self.children[move]
            bonus = 2 * prior * sqrt(self.visits) / (1 + child.visits)
            return -child.value + bonus

        return max(self.children, key=score)


def expand(node, board):
    outcome = board.outcome()
    if outcome is not None:
        if outcome.winner is None:
            return 0.
        return 1. if outcome.winner == board.turn else -1.
    node.children = {move: Node() for move in board.legal_moves}
    material = sum(weight * (len(board.pieces(piece, board.turn)) -
                             len(board.pieces(piece, not board.turn)))
                   for piece, weight in enumerate((1, 3, 3, 5, 9), start=1))
    return tanh(material / 12)


def search(position, simulations):
    root = Node()
    expand(root, position)
    if not root.children:
        raise ValueError("The game is over.")
    for _ in range(simulations):
        board = position.copy()
        node = root
        path = [root]
        while node.children:
            move = node.select()
            board.push(move)
            node = node.children[move]
            path.append(node)
        value = expand(node, board)
        for ancestor in reversed(path):
            ancestor.visits += 1
            ancestor.total += value
            value = -value
    return sorted(root.children.items(), key=lambda pair: pair[1].visits, reverse=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fen", default=PUZZLE)
    parser.add_argument("--simulations", type=int, default=500)
    args = parser.parse_args()
    if args.simulations < 1:
        parser.error("simulations must be positive")
    try:
        position = chess.Board(args.fen)
        if not position.is_valid():
            parser.error("invalid chess position")
        ranked = search(position, args.simulations)
    except ValueError as exc:
        parser.error(str(exc))
    print(position)
    for move, node in ranked[:5]:
        print(f"{position.san(move):8} visits={node.visits:4} value={-node.value:+.2f}")
