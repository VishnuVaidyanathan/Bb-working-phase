"""dials.py : which leftovers of a row's end still move when the row gets longer?
Uses the arithmetic of calc/stackcalc.py and calc/remainder.py (exact remainders).
Row = block 2, n stores of m, and a last store L.  For each modulus M, print the
remainder of the block at the end of the row, for n = 1..N.  A leftover that is
the same for every long row cannot carry news from one row to the next."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import stackcalc as S, remainder as R

def table(K, m, L, N, mods):
    D = S.Design(K, m)
    out = {}
    for M in mods:
        row = []
        for n in range(1, N + 1):
            W = D.row_end(2, [m] * n + [L])
            row.append(R.mod_(W, M, {}))
        out[M] = row
    return out

if __name__ == "__main__":
    K, m, N = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    mods = [int(x) for x in sys.argv[4].split(",")]
    for L in [int(x) for x in sys.argv[5].split(",")]:
        print(f"round +{K}, stores of {m}, last store {L}:")
        for M, row in table(K, m, L, N, mods).items():
            tail = row[3:]
            print(f"   mod {M:>2}: {' '.join(map(str,row))}   {'SETTLED' if len(set(tail))==1 else 'MOVES'}")
