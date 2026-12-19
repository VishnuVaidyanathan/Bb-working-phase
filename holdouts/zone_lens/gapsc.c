/* gapsc.c  STEPS < lines "TABLE RARE RIVER"  > out.tsv
   Gap rows with their runs.  A gap = river firings between two firings of the
   rare digit; only gaps of 4 or more are kept.  A reset = a kept gap less than
   two thirds of the one before.  A run = the kept gaps between two resets.
   Output: table, end, firings, resets, step of the last reset, step of the
   last firing, the run lengths in order (the last one is still open),
   and the last 30 kept gaps.
   Build: gcc -O3 -march=native -o gapsc gapsc.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TAPE (1L << 25)
#define MAXR 4000
static unsigned char tape[TAPE];
static int runs[MAXR];
static long long tail[30];

static int dig(char c) { return c <= '9' ? c - '0' : c - 'a' + 10; }

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: gapsc STEPS\n"); return 2; }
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
        int st = 0, nr = 0, cur = 0;
        long long step = 0, since = 0, n = 0, prev = -1, resets = 0, lastreset = 0, lastfire = 0, nk = 0;
        const char *end = "run";
        while (step < S) {
            int sy = tape[pos], d = 2 * st + sy;
            step++;
            if (d == river) since++;
            if (d == rare) {
                n++; lastfire = step;
                if (since >= 4) {
                    if (prev >= 0 && 3 * since < 2 * prev) {
                        resets++; lastreset = step;
                        if (nr < MAXR) runs[nr++] = cur;
                        cur = 0;
                    }
                    cur++; prev = since;
                    tail[nk % 30] = since; nk++;
                }
                since = 0;
            }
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
        printf("%s\t%s\t%lld\t%lld\t%lld\t%lld\t", t, end, n, resets, lastreset, lastfire);
        for (int i = (nr > 40 ? nr - 40 : 0); i < nr; i++) printf("%d,", runs[i]);
        printf("%d\t", cur);
        for (long long i = (nk > 30 ? nk - 30 : 0); i < nk; i++) printf("%lld ", tail[i % 30]);
        printf("\n");
    }
    return 0;
}
