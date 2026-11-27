import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return  
    n, p, m = map(int, data[:3])
    out_cnt = [[0] * m for _ in range(n + 1)]
    in_cnt = [[0] * m for _ in range(n + 1)]   
    idx = 3
    for _ in range(p):
        last_room = 0
        for step in range(m):
            room = int(data[idx])
            idx += 1
            if room:
                if last_room and last_room != room:
                    out_cnt[last_room][step - 1] += 1
                    in_cnt[room][step - 1] += 1
                last_room = room
    total_umbrellas = 0
    for b in range(1, n + 1):
        sent = 0
        received_before = 0
        needed = 0
        for t in range(m - 1):
            sent += out_cnt[b][t]
            if sent - received_before > needed:
                needed = sent - received_before
            received_before += in_cnt[b][t]
        total_umbrellas += needed
    print(total_umbrellas)

if __name__ == '__main__':
    solve()
