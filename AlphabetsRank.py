import sys

MIRROR_SELF = set("AHIMOTUVWXYovwx")
MIRROR_PAIR = {'b': 'd', 'd': 'b', 'p': 'q', 'q': 'p'}

WATER_SELF = set("BCDEHIOXox")
WATER_MAP = {'P': 'b', 'b': 'P', 'd': 'q', 'q': 'd', 'M': 'W', 'W': 'M', 'p': 'b'}

def mirror_cell(cell):
    ch, mf, wf = cell
    if wf:
        return (ch, mf ^ 1, wf)
    if mf:
        return (ch, 0, 0)
    if ch in MIRROR_SELF:
        return (ch, 0, 0)
    if ch in MIRROR_PAIR:
        return (MIRROR_PAIR[ch], 0, 0)
    return (ch, 1, 0)

def water_cell(cell):
    ch, mf, wf = cell
    if mf:
        return (ch, mf, wf ^ 1)
    if wf:
        return (ch, 0, 0)
    if ch in WATER_SELF:
        return (ch, 0, 0)
    if ch in WATER_MAP:
        return (WATER_MAP[ch], 0, 0)
    return (ch, 0, 1)

def matrix_rank(mat):
    rows = len(mat)
    cols = len(mat[0]) if rows else 0
    a = [row[:] for row in mat]
    r = 0
    eps = 1e-9
    for c in range(cols):
        if r >= rows:
            break
        piv = r
        for i in range(r + 1, rows):
            if abs(a[i][c]) > abs(a[piv][c]):
                piv = i
        if abs(a[piv][c]) <= eps:
            continue
        a[r], a[piv] = a[piv], a[r]
        inv = 1.0 / a[r][c]
        for j in range(c, cols):
            a[r][j] *= inv
        for i in range(rows):
            if i != r and abs(a[i][c]) > eps:
                factor = a[i][c]
                for j in range(c, cols):
                    a[i][j] -= factor * a[r][j]
        r += 1
    return r

def solve():
    raw_lines = sys.stdin.read().splitlines()
    while raw_lines and not raw_lines[0].strip():
        raw_lines.pop(0)
    while raw_lines and not raw_lines[-1].strip():
        raw_lines.pop()
    if not raw_lines:
        return

    try:
        r = int(raw_lines[0].strip())
        c = int(raw_lines[1].strip())
        if r <= 0 or c <= 0 or len(raw_lines) < r + 3:
            sys.stdout.write("-1")
            return

        grid = []
        for i in range(r):
            parts = raw_lines[2 + i].strip().split()
            if len(parts) != c:
                sys.stdout.write("-1")
                return
            row = []
            for ch in parts:
                if len(ch) != 1 or not (('A' <= ch <= 'Z') or ('a' <= ch <= 'z')):
                    sys.stdout.write("-1")
                    return
                row.append((ch, 0, 0))
            grid.append(row)

        k = int(raw_lines[2 + r].strip())
    except Exception:
        sys.stdout.write("-1")
        return

    for step in range(k):
        op =
