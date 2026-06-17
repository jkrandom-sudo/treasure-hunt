"""Core logic for Treasure Hunt."""
import random

DIFFICULTY_CONFIG = {
    "easy": {"size": 5, "moves": 12, "traps": 3, "bonus": 1},
    "normal": {"size": 6, "moves": 14, "traps": 6, "bonus": 2},
    "hard": {"size": 7, "moves": 16, "traps": 10, "bonus": 3},
}
DIRECTIONS = {
    "w": (-1, 0), "up": (-1, 0), "u": (-1, 0), "上": (-1, 0),
    "s": (1, 0), "down": (1, 0), "d": (1, 0), "下": (1, 0),
    "a": (0, -1), "left": (0, -1), "l": (0, -1), "左": (0, -1),
    "r": (0, 1), "right": (0, 1), "e": (0, 1), "右": (0, 1),
}


def config(difficulty):
    return DIFFICULTY_CONFIG.get(difficulty, DIFFICULTY_CONFIG["normal"])


def distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def in_bounds(pos, size):
    return 0 <= pos[0] < size and 0 <= pos[1] < size


def make_board(difficulty, rng=None):
    rng = rng or random
    cfg = config(difficulty)
    size = cfg["size"]
    start = (0, 0)
    cells = [(r, c) for r in range(size) for c in range(size) if (r, c) != start]
    treasure = rng.choice(cells)
    trap_candidates = [cell for cell in cells if cell != treasure]
    traps = set(rng.sample(trap_candidates, cfg["traps"]))
    return {"size": size, "start": start, "player": start,
            "treasure": treasure, "traps": traps, "visited": {start}}


def normalize_move(text):
    return DIRECTIONS.get(text.strip().lower())


def move_player(board, move):
    delta = normalize_move(move)
    if delta is None:
        return "invalid", board["player"]
    new_pos = (board["player"][0] + delta[0], board["player"][1] + delta[1])
    if not in_bounds(new_pos, board["size"]):
        return "wall", board["player"]
    board["player"] = new_pos
    board["visited"].add(new_pos)
    if new_pos == board["treasure"]:
        return "treasure", new_pos
    if new_pos in board["traps"]:
        return "trap", new_pos
    return "moved", new_pos


def hint(board):
    d = distance(board["player"], board["treasure"])
    if d == 0:
        return "found"
    if d <= 2:
        return "hot"
    if d <= board["size"]:
        return "warm"
    return "cold"


def render(board, reveal=False):
    rows = []
    for r in range(board["size"]):
        row = []
        for c in range(board["size"]):
            pos = (r, c)
            if pos == board["player"]:
                ch = "P"
            elif reveal and pos == board["treasure"]:
                ch = "T"
            elif reveal and pos in board["traps"]:
                ch = "X"
            elif pos in board["visited"]:
                ch = "."
            else:
                ch = "?"
            row.append(ch)
        rows.append(" ".join(row))
    return "\n".join(rows)


def score_for(difficulty, moves_left, found=True):
    if not found:
        return 0
    cfg = config(difficulty)
    return (50 + moves_left * 10) * cfg["bonus"]
