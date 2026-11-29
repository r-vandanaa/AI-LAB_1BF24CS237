"""Connect 4 (4-in-a-row, 6x7) with depth-limited Alpha-Beta Pruning.
MAX = 'X' (1), MIN = 'O' (2). Center-first move ordering improves pruning."""
import math

ROWS, COLS = 6, 7
ORDER = [3, 2, 4, 1, 5, 0, 6]
nodes = 0

def new_board(): return [['.']*COLS for _ in range(ROWS)]
def valid_moves(b): return [c for c in ORDER if b[0][c] == '.']

def drop(b, col, p):
    for r in range(ROWS-1, -1, -1):
        if b[r][col] == '.':
            b[r][col] = p
            return r

def undo(b, col):
    for r in range(ROWS):
        if b[r][col] != '.':
            b[r][col] = '.'
            return

def has_won(b, p):
    for r in range(ROWS):
        for c in range(COLS):
            for dr, dc in ((0,1),(1,0),(1,1),(1,-1)):
                if all(0 <= r+k*dr < ROWS and 0 <= c+k*dc < COLS
                       and b[r+k*dr][c+k*dc] == p for k in range(4)):
                    return True
    return False

def score_window(w, p):
    o = 'O' if p == 'X' else 'X'
    if w.count(p) == 4: return 100
    if w.count(p) == 3 and w.count('.') == 1: return 5
    if w.count(p) == 2 and w.count('.') == 2: return 2
    if w.count(o) == 3 and w.count('.') == 1: return -4
    return 0

def evaluate(b, p='X'):
    s = [b[r][COLS//2] for r in range(ROWS)].count(p) * 3   # center bonus
    for r in range(ROWS):
        for c in range(COLS):
            for dr, dc in ((0,1),(1,0),(1,1),(1,-1)):
                if 0 <= r+3*dr < ROWS and 0 <= c+3*dc < COLS:
                    s += score_window([b[r+k*dr][c+k*dc] for k in range(4)], p)
    return s

def is_terminal(b):
    return has_won(b,'X') or has_won(b,'O') or not valid_moves(b)

def minimax(b, depth, is_max):
    global nodes
    nodes += 1
    if has_won(b,'X'): return 1_000_000 + depth
    if has_won(b,'O'): return -1_000_000 - depth
    if depth == 0 or not valid_moves(b): return evaluate(b) if depth == 0 else 0
    best = -math.inf if is_max else math.inf
    for c in valid_moves(b):
        drop(b, c, 'X' if is_max else 'O')
        v = minimax(b, depth-1, not is_max)
        undo(b, c)
        best = max(best, v) if is_max else min(best, v)
    return best

def alphabeta(b, depth, alpha, beta, is_max):
    global nodes
    nodes += 1
    if has_won(b,'X'): return 1_000_000 + depth
    if has_won(b,'O'): return -1_000_000 - depth
    if depth == 0 or not valid_moves(b): return evaluate(b) if depth == 0 else 0
    if is_max:
        value = -math.inf
        for c in valid_moves(b):
            drop(b, c, 'X')
            value = max(value, alphabeta(b, depth-1, alpha, beta, False))
            undo(b, c)
            alpha = max(alpha, value)
            if alpha >= beta: break
        return value
    value = math.inf
    for c in valid_moves(b):
        drop(b, c, 'O')
        value = min(value, alphabeta(b, depth-1, alpha, beta, True))
        undo(b, c)
        beta = min(beta, value)
        if alpha >= beta: break
    return value

def best_move(b, p, depth):
    is_max = (p == 'X')
    best_val = -math.inf if is_max else math.inf
    move = valid_moves(b)[0]
    for c in valid_moves(b):
        drop(b, c, p)
        v = alphabeta(b, depth-1, -math.inf, math.inf, not is_max)
        undo(b, c)
        if (is_max and v > best_val) or (not is_max and v < best_val):
            best_val, move = v, c
    return move

def show(b):
    for row in b: print(' '.join(row))
    print('0 1 2 3 4 5 6\n')

if __name__ == "__main__":
    # 1) Pruning efficiency on empty board
    D = 5
    b = new_board()
    nodes = 0; v1 = minimax(b, D, True);                         n1 = nodes
    nodes = 0; v2 = alphabeta(b, D, -math.inf, math.inf, True);  n2 = nodes
    print(f"=== Node count, empty board, depth {D} ===")
    print(f"Minimax    : value={v1}, nodes={n1}")
    print(f"Alpha-Beta : value={v2}, nodes={n2}")
    print(f"Nodes saved: {n1-n2} ({100*(n1-n2)/n1:.1f}%)\n")

    # 2) AI vs AI (X depth 5, O depth 4)
    print("=== AI X (depth 5) vs AI O (depth 4) ===")
    b, p, turn = new_board(), 'X', 0
    depths = {'X': 5, 'O': 4}
    while not is_terminal(b):
        c = best_move(b, p, depths[p])
        drop(b, c, p)
        turn += 1
        print(f"Move {turn}: {p} drops in column {c}")
        if turn % 6 == 0 or is_terminal(b): show(b)
        p = 'O' if p == 'X' else 'X'
    show(b)
    print("Result:", "X wins" if has_won(b,'X') else "O wins" if has_won(b,'O') else "Draw")
