/* gapsb.c  STEPS < lines "TABLE RARE RIVER"  > out.tsv
   Batch form of gaps.c.  For each table: the row of gaps (river firings
   between two firings of the rare digit), then two numbers read off it:
     firings  = how often the rare digit fired
     descents = how often a gap of 4 or more is followed (among gaps of 4 or
                more) by one less than two thirds of it: a reset.
   No reset = one counter.  Resets = a counter over a counter.
   Output: table, end, firings, descents, the gaps of 4 or more (at most 60, the last ones).
   Build: gcc -O3 -march=native -o gapsb gapsb.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TAPE (1L << 24)
#define MAXG 100000
static unsigned char tape[TAPE];
static long long g[MAXG];

static int dig(char c) { return c <= '9' ? c - '0' : c - 'a' + 10; }

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: gapsb STEPS\n"); return 2; }
    long long S = atoll(argv[1]);
    char t[256], a[8], b[8];
    while (scanf("%255s %7s %7s", t, a, b) == 3) {
        int rare = dig(a[0]), river = dig(b[0]);
        int wr[8][2], mv[8][2], nx[8][2], ns = 0;
        for (const char *p = t; *p && ns < 8;) {
            for (int s = 0; s < 2; s++) {
                if (p[0] == '-' || p[2] == 'Z') { wr[ns][s] = 1; mv[ns][s] = 1; nx[ns][s] = -1; }
                else { wr[ns][s] = p[0] - '0'; mv[ns][s] = (p[1] == 'R') ? 1 : -1; nx[ns][s] = p[2] - 'A'; }
                p += 3;
            }
            ns++;
            if (*p == '_') p++;
        }
        long pos = TAPE / 2, lo = pos, hi = pos;
        int st = 0;
        long long step = 0, since = 0, n = 0, nb = 0;
        const char *end = "run";
        while (step < S) {
            int sy = tape[pos], d = 2 * st + sy;
            step++;
            if (d == river) since++;
            if (d == rare) { n++; if (since >= 4 && nb < MAXG) g[nb++] = since; since = 0; }
            int nxt = nx[st][sy];
            if (nxt < 0) { end = "halt"; break; }
            tape[pos] = wr[st][sy];
            pos += mv[st][sy];
            if (pos < lo) lo = pos;
            if (pos > hi) hi = pos;
            st = nxt;
            if (pos <= 1 || pos >= TAPE - 2) { end = "edge"; break; }
        }
        memset(tape + lo - 1, 0, hi - lo + 3);
        long long desc = 0;
        for (long long i = 0; i + 1 < nb; i++) if (3 * g[i + 1] < 2 * g[i]) desc++;
        printf("%s\t%s\t%lld\t%lld\t", t, end, n, desc);
        for (long long i = nb > 60 ? nb - 60 : 0; i < nb; i++) printf("%lld ", g[i]);
        printf("\n");
    }
    return 0;
}
