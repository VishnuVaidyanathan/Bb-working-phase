"""tailpile.py : does a tail that piles up carry more news than one ending?

The stack design of calc/stackcalc.py: round +K, stores of m, leftover RH halts.
At the end of a row the block W is cut:  W + K = q*m + r.  r = RH halts.
Otherwise the next row is  block m, (q-1) stores of m, and a last store r (none when r = 0).

  plain  : the design as it is.  The old last store is gone; the tail is [r].
  piled  : the one change tested here.  The old tail stays behind the new last
           store:  tail = [r] + old tail   (nothing is added when r = 0).

A tower-long row cannot be written out.  Its end is read from rows of n and n+1
stores: if the two leftovers agree, the value is taken as settled.
For each (K, m, RH) and each first tail, the chain of leftovers is followed until
the halting leftover, a repeat (it would go round for ever), or the round limit.

Usage: python3 tailpile.py MAXROUNDS 'K,m;K,m;...'"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
import stackcalc as S, remainder as R

N0 = 4


def end_leftover(D, K, m, tail):
    """leftover of the cut at the end of a long row with this tail; None if not settled"""
    vals = []
    for n in (N0, N0 + 1):
        W = D.row_end(m, [m] * n + list(tail))
        vals.append((R.mod_(W, m, {}) + K) % m)
    return vals[0] if len(set(vals)) == 1 else None


def chain(K, m, RH, r0, piled, maxrounds):
    D = S.Design(K, m)
    tail = [r0] if r0 else []
    seen = {tuple(tail)}
    path = [r0]
    for rounds in range(1, maxrounds + 1):
        r = end_leftover(D, K, m, tail)
        if r is None:
            return path, "not settled"
        path.append(r)
        if r == RH:
            return path, "HALT after %d long rows" % rounds
        if piled:
            tail = ([r] if r else []) + tail
        else:
            tail = [r] if r else []
        if tuple(tail) in seen:
            return path, "repeats: never halts"
        seen.add(tuple(tail))
    return path, "still going after %d long rows" % maxrounds


if __name__ == "__main__":
    maxrounds = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    grid = [(int(a), int(b)) for a, b in (x.split(',') for x in sys.argv[2].split(';'))]
    for K, m in grid:
        for RH in range(0, m):
            for r0 in range(0, m):
                if r0 == RH:
                    continue
                a, va = chain(K, m, RH, r0, False, maxrounds)
                b, vb = chain(K, m, RH, r0, True, maxrounds)
                print(f"K={K} m={m} RH={RH} first tail {r0} | plain {a} {va} | piled {b} {vb}", flush=True)
