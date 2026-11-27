import sys

def solve():
    raw = sys.stdin.read().split()
    if not raw:
        return

    n, p, m = map(int, raw[:3])
    leave = [[0] * m for _ in range(n + 1)]
    arrive = [[0] * m for _ in range(n + 1)]

    ptr = 3
    for _ in range(p):
        prev = 0
        for step in range(m):
            bldg = int(raw[ptr])
            ptr += 1
            if bldg:
                if prev and prev != bldg:
                    leave[prev][step - 1] += 1
                    arrive[bldg][step - 1] += 1
                prev = bldg

    ans = 0
    for b in range(1, n + 1):
        out_sum = 0
        in_prev = 0
        peak = 0
        for t in range(m - 1):
            out_sum += leave[b][t]
            if out_sum - in_prev > peak:
                peak = out_sum - in_prev
            in_prev += arrive[b][t]
        ans += peak

    sys.stdout.write(str(ans))

if __name__ == '__main__':
    solve()
