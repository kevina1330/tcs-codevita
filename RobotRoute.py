import sys
import heapq

def solve():
    tokens = sys.stdin.read().split()
    if not tokens:
        return

    n = int(tokens[0])
    m = int(tokens[1])
    b_cap = int(tokens[2])
    t_lim = int(tokens[3])
    grid = tokens[4:4 + n]

    sr = sc = 0
    for r in range(n):
        c = grid[r].find('S')
        if c != -1:
            sr, sc = r, c
            break

    # State: (time, r, c, battery, phase, clock)
    # phase: 0 = before pickup, 1 = picked up (unsanitized), 2 = picked up & sanitized
    pq = [(0, sr, sc, b_cap, 0, 0)]
    best = {}

    while pq:
        tm, r, c, bat, phase, clk = heapq.heappop(pq)
        key = (r, c, bat, phase, clk, tm & 1)
        if best.get(key, 10**9) <= tm:
            continue
        best[key] = tm

        if phase == 2 and grid[r][c] == 'D':
            sys.stdout.write(str(tm))
            return

        # Action 1: Wait (1 min, 0 battery)
        if phase == 0 or clk + 1 <= t_lim:
            n_clk = 0 if phase == 0 else clk + 1
            n_tm = tm + 1
            n_key = (r, c, bat, phase, n_clk, n_tm & 1)
            if best.get(n_key, 10**9) > n_tm:
                heapq.heappush(pq, (n_tm, r, c, bat, phase, n_clk))

        # Action 2: Charge on 'C' (1 min, sets battery to b_cap)
        if grid[r][c] == 'C' and bat < b_cap:
            if phase == 0 or clk + 1 <= t_lim:
                n_clk = 0 if phase == 0 else clk + 1
                n_tm = tm + 1
                n_key = (r, c, b_cap, phase, n_clk, n_tm & 1)
                if best.get(n_key, 10**9) > n_tm:
                    heapq.heappush(pq, (n_tm, r, c, b_cap, phase, n_clk))

        # Action 3: Move to 4-connected neighbors
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if not (0 <= nr < n and 0 <= nc < m):
                continue
            cell = grid[nr][nc]
            if cell == '#':
                continue
            if cell == 'G' and (tm & 1):
                continue
            if cell == 'W' and phase > 0:
                continue
            if cell == 'D' and phase == 1:
                continue

            dur = 2 if cell == 'X' else 1
            cost = 2 if cell == 'W' else 1
            if bat < cost:
                continue

            if phase > 0 and clk + dur > t_lim:
                continue

            n_phase = phase
            n_clk = 0 if phase == 0 else clk + dur
            if cell == 'P' and phase == 0:
                n_phase = 1
                n_clk = 0
            elif cell == 'H' and phase == 1:
                n_phase = 2

            n_tm = tm + dur
            n_bat = bat - cost
            n_key = (nr, nc, n_bat, n_phase, n_clk, n_tm & 1)
            if best.get(n_key, 10**9) > n_tm:
                heapq.heappush(pq, (n_tm, nr, nc, n_bat, n_phase, n_clk))

    sys.stdout.write("-1")

if __name__ == '__main__':
    solve()
