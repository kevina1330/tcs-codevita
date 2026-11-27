import sys

def solve():
    tokens = sys.stdin.read().split()
    if not tokens:
        return

    n = int(tokens[0])
    h = int(tokens[1])
    b_cap = int(tokens[2])
    weights = [int(tokens[3 + i]) for i in range(h)]

    # Precompute bit-flip cost for every XOR mask up to 2^H - 1
    max_mask = 1 << h
    flip_cost = [0] * max_mask
    for m in range(1, max_mask):
        lsb = m & -m
        bit_idx = lsb.bit_length() - 1
        flip_cost[m] = flip_cost[m ^ lsb] + weights[bit_idx]

    INF = 10**9
    # dp[(mask, breath)] = minimum finger movement cost
    dp = {(0, b_cap): 0}
    pos = 3 + h

    for _ in range(n):
        kind = tokens[pos]
        pos += 1
        nxt_dp = {}

        if kind == 'R':
            gain = int(tokens[pos])
            pos += 1
            for (mask, br), cost in dp.items():
                nbr = br + gain
                if nbr > b_cap:
                    nbr = b_cap
                key = (mask, nbr)
                if nxt_dp.get(key, INF) > cost:
                    nxt_dp[key] = cost

        else:  # 'N'
            k = int(tokens[pos])
            pos += 1
            choices = []
            for _ in range(k):
                cmask = int(tokens[pos])
                cbreath = int(tokens[pos + 1])
                pos += 2
                choices.append((cmask, cbreath))

            for (mask, br), cost in dp.items():
                for cmask, cbreath in choices:
                    if br >= cbreath:
                        ncost = cost + flip_cost[mask ^ cmask]
                        key = (cmask, br - cbreath)
                        if nxt_dp.get(key, INF) > ncost:
                            nxt_dp[key] = ncost

        dp = nxt_dp
        if not dp:
            sys.stdout.write("-1")
            return

    ans = min(dp.values())
    sys.stdout.write(str(ans))

if __name__ == '__main__':
    solve()
