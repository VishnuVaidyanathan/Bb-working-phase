/* stage1.c  STEPS FIRST_LINE  < tables  > hits
   First stage of the zone screen.  Reads one table per line from standard
   input (FIRST_LINE is the line number of the first one, for the report).
   Runs each for STEPS steps from a blank tape, sorts the 14 digits into zones
   (same rules as zone_read.py) and prints only the tables that have at least
   one digit in each of the four zones: filler, river, rare, asleep.
   Output: line number, table, profile filler/river/rare/asleep/never.
   Build: gcc -O3 -march=native -o stage1 stage1.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define TAPE (1L << 22)
static unsigned char tape[TAPE];

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: stage1 STEPS FIRST_LINE\n"); return 2; }
    long long S = atoll(argv[1]), lineno = atoll(argv[2]) - 1;
    long long c2 = S / 4, seen = 0, halted = 0, edge = 0, hits = 0;
    char line[1024];
    while (fgets(line, sizeof line, stdin)) {
        lineno++;
        char t[256];
        if (sscanf(line, "%255s", t) != 1) continue;
        int wr[8][2], mv[8][2], nx[8][2], ns = 0, ok = 1;
        for (const char *p = t; *p && ns < 8;) {
            for (int s = 0; s < 2; s++) {
                if (!p[0] || !p[1] || !p[2]) { ok = 0; break; }
                if (p[0] == '-' || p[2] == 'Z') { wr[ns][s] = 1; mv[ns][s] = 1; nx[ns][s] = -1; }
                else { wr[ns][s] = p[0] - '0'; mv[ns][s] = (p[1] == 'R') ? 1 : -1; nx[ns][s] = p[2] - 'A'; }
                p += 3;
            }
            if (!ok) break;
            ns++;
            if (*p == '_') p++;
        }
        if (!ok || ns != 7) continue;
        seen++;
        long long cnt[14] = {0}, b[14] = {0}, last[14] = {0};
        long pos = TAPE / 2, lo = pos, hi = pos;
        int st = 0, stop = 0;
        long long step = 0;
        while (step < S) {
            int sy = tape[pos], d = 2 * st + sy;
            step++;
            cnt[d]++; last[d] = step;
            int n = nx[st][sy];
            if (n < 0) { stop = 1; break; }
            tape[pos] = wr[st][sy];
            pos += mv[st][sy];
            if (pos < lo) lo = pos;
            if (pos > hi) hi = pos;
            st = n;
            if (pos <= 1 || pos >= TAPE - 2) { stop = 2; break; }
            if (step == c2) memcpy(b, cnt, sizeof cnt);
        }
        memset(tape + lo - 1, 0, hi - lo + 3);
        if (stop == 1) { halted++; continue; }
        if (stop == 2) { edge++; continue; }
        int z[5] = {0, 0, 0, 0, 0};
        for (int d = 0; d < 14; d++) {
            if (cnt[d] == 0) z[4]++;
            else if (last[d] <= S / 16) z[3]++;
            else {
                double al = b[d] > 0 ? log((double)cnt[d] / (double)b[d]) / log(4.0) : 1.0;
                if (al >= 0.85) z[0]++; else if (al >= 0.30) z[1]++; else z[2]++;
            }
        }
        if (z[0] && z[1] && z[2] && z[3]) {
            hits++;
            printf("%lld\t%s\t%d/%d/%d/%d/%d\n", lineno, t, z[0], z[1], z[2], z[3], z[4]);
        }
    }
    fprintf(stderr, "seen %lld halted %lld edge %lld hits %lld (last line %lld)\n", seen, halted, edge, hits, lineno);
    return 0;
}
