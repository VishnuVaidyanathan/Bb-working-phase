"""tailtable.py K m MAXLEN : the leftover at the end of a long row, for every tail.
A tail is the list of last stores (each 1..m-1), newest first.  Prints the table
and says how many of the entries the leftover depends on."""
import sys, itertools
sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
import stackcalc as S, remainder as R
K, m, L = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
D = S.Design(K, m)
def left(tail):
    v = []
    for n in (4, 5):
        W = D.row_end(m, [m] * n + list(tail)); v.append((R.mod_(W, m, {}) + K) % m)
    return v[0] if v[0] == v[1] else None
E = {}
for ln in range(0, L + 1):
    for t in itertools.product(range(1, m), repeat=ln):
        E[t] = left(t)
        print(''.join(map(str, t)) or '-', '->', E[t], flush=True)
for d in range(0, L + 1):
    ok = all(E[t] == E[t[:d]] for t in E if len(t) >= d)
    print(f"leftover decided by the newest {d} entries alone: {ok}")
