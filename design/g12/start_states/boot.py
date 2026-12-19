"""boot.py TABLE [MAXSTEPS] : for each start state, run from a blank tape and
print the tape at the first clean 'drain start': state G reading 0 with the
left side exactly `1 00 10 10`.  The right side is read as a list: runs of
`10` between `00` walls, then whatever is left (the tail)."""
import sys


def parse(t):
    rows = t.split("_")
    tab = {}
    for s, r in enumerate(rows):
        for sy in (0, 1):
            e = r[3 * sy:3 * sy + 3]
            tab[(s, sy)] = None if e[2] in "Z-" else (int(e[0]), 1 if e[1] == "R" else -1, ord(e[2]) - 65)
    return tab, len(rows)


def read_right(cells):
    """cells: list of bits right of the head (head cell included)."""
    s = "".join(map(str, cells)).rstrip("0")
    out, i = [], 0
    # expect 00 (10)^n 00 (10)^n ... then tail
    while s.startswith("00", i):
        j = i + 2
        n = 0
        while s.startswith("10", j) and not s.startswith("1011", j):   # `10 11` is the start of the tail
            n += 1
            j += 2
        if n == 0:
            break
        out.append(n)
        i = j
    return out, s[i:]


def run(tab, start, maxsteps):
    tape, pos, st = {}, 0, start
    for step in range(1, maxsteps + 1):
        sy = tape.get(pos, 0)
        e = tab[(st, sy)]
        if e is None:
            return ("HALT", step, sum(tape.values()) + (1 - sy))
        tape[pos] = e[0]
        pos += e[1]
        st = e[2]
        if st == 6 and tape.get(pos, 0) == 0:
            lo = min(tape)
            left = "".join(str(tape.get(i, 0)) for i in range(lo, pos)).lstrip("0")
            if left == "1001010":
                hi = max(tape)
                right = [tape.get(i, 0) for i in range(pos, hi + 1)]
                return ("CLEAN", step, read_right(right))
    return ("NONE", maxsteps, None)


if __name__ == "__main__":
    t = sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 200000
    tab, ns = parse(t)
    for s in range(ns):
        kind, step, info = run(tab, s, n)
        if kind == "CLEAN":
            lst, tail = info
            print(f"start {chr(65 + s)}: step {step:>6}  list {lst}  tail {tail}")
        else:
            print(f"start {chr(65 + s)}: {kind} at step {step} {info if info else ''}")
