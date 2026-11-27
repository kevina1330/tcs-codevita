import sys

def main():
    tokens = sys.stdin.read().split()
    if not tokens:
        return

    n = int(tokens[0])
    q = int(tokens[1])
    ram = [0] * n
    retired = set()
    out = []
    pos = 2

    for _ in range(q):
        op = tokens[pos]
        pos += 1

        if op == "ALLOCATE":
            pid = int(tokens[pos])
            size = int(tokens[pos + 1])
            pos += 2
            if pid in retired:
                continue

            if pid in ram:
                end = n - 1 - ram[::-1].index(pid)
                if end + size < n and all(ram[i] == 0 for i in range(end + 1, end + size + 1)):
                    for i in range(end + 1, end + size + 1):
                        ram[i] = pid
            else:
                streak = 0
                for i in range(n):
                    streak = streak + 1 if ram[i] == 0 else 0
                    if streak == size:
                        for j in range(i - size + 1, i + 1):
                            ram[j] = pid
                        break

        elif op == "FREE":
            pid = int(tokens[pos])
            size = int(tokens[pos + 1])
            pos += 2
            held = ram.count(pid)
            if held == 0 or size > held:
                continue

            end = n - 1 - ram[::-1].index(pid)
            for i in range(end - size + 1, end + 1):
                ram[i] = 0
            if size == held:
                retired.add(pid)

        elif op == "COMPACT":
            used = [x for x in ram if x]
            ram = used + [0] * (n - len(used))

        elif op == "REPORT":
            free_total = 0
            best_block = 0
            block_cnt = 0
            cur = 0
            for x in ram:
                if x == 0:
                    free_total += 1
                    cur += 1
                    if cur == 1:
                        block_cnt += 1
                    if cur > best_block:
                        best_block = cur
                else:
                    cur = 0
            out.append(f"{free_total} {best_block} {block_cnt}")

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    main()
