"""zone_read.py FILE... : read zones.c output and sort every digit into a zone.

  filler  count grows like the steps           (exponent >= 0.85)
  river   count grows like the square root     (0.30 .. 0.85)
  rare    count hardly grows, but still fires  (< 0.30)
  asleep  fired early, then silent for the last 15/16 of the run
  never   not used at all
Exponent = log(count at S / count at S/4) / log 4.
Prints one line per machine: profile F/R/r/a/n and the digits in each zone."""
import math
import sys

H = "0123456789abcd"


def zones(fields, S):
    z = {"filler": [], "river": [], "rare": [], "asleep": [], "never": []}
    for d, x in enumerate(fields):
        a, b, c, last = map(int, x.split(","))
        if c == 0:
            z["never"].append((H[d], 0))
        elif last <= S // 16:
            z["asleep"].append((H[d], c))
        else:
            al = math.log(c / b) / math.log(4) if b > 0 else 1.0
            k = "filler" if al >= 0.85 else "river" if al >= 0.30 else "rare"
            z[k].append((H[d], c))
    return z


def read(path):
    out = []
    for l in open(path):
        p = l.rstrip("\n").split("\t")
        S = int(p[2])
        z = zones(p[4:], S)
        prof = tuple(len(z[k]) for k in ("filler", "river", "rare", "asleep", "never"))
        out.append((p[0], p[1], prof, z))
    return out


if __name__ == "__main__":
    for path in sys.argv[1:]:
        for tm, end, prof, z in read(path):
            s = " ".join(k[0] + ":" + "".join(d for d, _ in z[k]) for k in ("filler", "river", "rare", "asleep") if z[k])
            print(tm, end, "%d/%d/%d/%d/%d" % prof, s)
