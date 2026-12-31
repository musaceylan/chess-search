# Find checkmate with Monte Carlo tree search

Give a chess engine a fixed simulation budget. Which candidate move earns the most visits? This example uses the selection and backup ideas from AlphaZero with uniform move priors and a hand-written material score. It has no self-play training or neural policy.

## Run locally

Use Python 3.11 or 3.12. The commands below use a virtual environment on macOS or Linux.

```sh
git clone https://github.com/musaceylan/chess-search.git
cd chess-search
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
python test_main.py
```

The default board has several mates in one. A sample run selected **Qf8#** after 500 simulations. The `#` means checkmate. The report shows the five most visited moves, their visit counts and values from the root player's perspective.

## Read the search

Each simulation descends the tree by balancing a move's estimated value with an exploration bonus. At a new leaf, the engine generates legal moves and evaluates material. Terminal results take precedence. Scores change sign at every ply as the player to move changes. A checkmated child therefore has value −1 and scores +1 for its parent.

## Experiment

```sh
python main.py --simulations 5
python main.py --simulations 500 --fen "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
```

With a tiny budget, move ordering can dominate. The initial position also exposes the limits of material alone. An opening move can improve development without changing the material balance.

**Interview prompt** · What would a learned policy change? It would allocate more early exploration to promising moves. A separate value prediction could replace the hand-written leaf score.

---

Part of the [Zero-to-Agent ML projects](https://github.com/musaceylan/zero-to-agent/tree/main/ml-projects). Project idea inspired by [Dylan Tombs](https://www.instagram.com/reel/DhnMk9ah_2R/).
