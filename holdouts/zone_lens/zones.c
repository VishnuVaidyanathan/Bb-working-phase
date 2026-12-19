/* zones.c  LIST STEPS  > out.tsv
   The digit lens as a screen.  For each table in LIST (first column), run
   STEPS steps from a blank tape, started in A.  One digit per step:
   digit = 2*state + symbol read.
   For every digit print: count at STEPS/16, at STEPS/4, at STEPS, and the last
   step at which it fired.  A machine that halts or leaves the tape is marked.
   Build: gcc -O3 -march=native -o zones zones.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TAPE (1L << 24)
static unsigned char tape[TAPE];

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: zones LIST STEPS\n"); return 2; }
    FILE *f = fopen(argv[1], "r");
    long long S = atoll(argv[2]);
    long long c1 = S / 16, c2 = S / 4;
    char line[4096];
    while (fgets(line, sizeof line, f)) {
        char t[256];
        if (sscanf(line, "%255s", t) != 1) continue;
        if (t[0] == '#' || strncmp(t, "machine", 7) == 0) continue;
        int wr[16][2], mv[16][2], nx[16][2], ns = 0, ok = 1;
        for (const char *p = t; *p && ns < 16;) {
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
        long long cnt[14] = {0}, a[14] = {0}, b[14] = {0}, last[14] = {0};
        long pos = TAPE / 2, lo = pos, hi = pos;
        int st = 0;
        long long step = 0;
        const char *end = "run";
        while (step < S) {
            int sy = tape[pos], d = 2 * st + sy;
            step++;
            cnt[d]++; last[d] = step;
            int n = nx[st][sy];
            if (n < 0) { end = "halt"; break; }
            tape[pos] = wr[st][sy];
            pos += mv[st][sy];
            if (pos < lo) lo = pos;
            if (pos > hi) hi = pos;
            st = n;
            if (pos <= 1 || pos >= TAPE - 2) { end = "edge"; break; }
            if (step == c1) memcpy(a, cnt, sizeof cnt);
            if (step == c2) memcpy(b, cnt, sizeof cnt);
        }
        printf("%s\t%s\t%lld\t%ld", t, end, step, hi - lo + 1);
        for (int d = 0; d < 14; d++) printf("\t%lld,%lld,%lld,%lld", a[d], b[d], cnt[d], last[d]);
        printf("\n");
        memset(tape + lo - 1, 0, hi - lo + 3);
    }
    return 0;
}
