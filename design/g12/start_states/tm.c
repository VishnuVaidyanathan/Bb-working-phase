/* tm.c  TABLE START_STATE MAX_STEPS
   Plain Turing machine run from a blank tape, started in any state.
   Prints: halted or not, steps, ones, and the tape as run lengths (head marked).
   Build: gcc -O3 -o tm tm.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TAPE (1L << 28)
static unsigned char *tape;

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: tm TABLE START MAXSTEPS\n"); return 2; }
    const char *t = argv[1];
    int start = argv[2][0] - 'A';
    long long maxsteps = atoll(argv[3]);
    int wr[26][2], mv[26][2], nx[26][2], ns = 0;
    for (const char *p = t; *p; ) {
        for (int s = 0; s < 2; s++) {
            if (p[0] == '-') { wr[ns][s] = 1; mv[ns][s] = 1; nx[ns][s] = -1; }
            else {
                wr[ns][s] = p[0] - '0'; mv[ns][s] = (p[1] == 'R') ? 1 : -1;
                nx[ns][s] = (p[2] == 'Z') ? -1 : p[2] - 'A';
            }
            p += 3;
        }
        ns++;
        if (*p == '_') p++;
    }
    tape = calloc(TAPE, 1);
    long pos = TAPE / 2, lo = pos, hi = pos;
    int st = start;
    long long steps = 0;
    int halted = 0;
    while (steps < maxsteps) {
        int sy = tape[pos];
        int n = nx[st][sy];
        tape[pos] = wr[st][sy];
        pos += mv[st][sy];
        steps++;
        if (pos < lo) lo = pos;
        if (pos > hi) hi = pos;
        if (n < 0) { halted = 1; break; }
        st = n;
        if (pos <= 1 || pos >= TAPE - 2) { printf("OUT OF TAPE at step %lld\n", steps); break; }
    }
    long ones = 0;
    for (long i = lo; i <= hi; i++) ones += tape[i];
    printf("start %c | %s | steps %lld | ones %ld | width %ld | state %c\n",
           'A' + start, halted ? "HALT" : "running", steps, ones, hi - lo + 1, halted ? 'Z' : 'A' + st);
    /* run-length print, head marked */
    long i = lo;
    int count = 0;
    while (i <= hi && count < 400) {
        long j = i;
        while (j <= hi && tape[j] == tape[i] && j != pos) j++;
        if (i == pos) { printf("[%c]", halted ? 'Z' : 'A' + st); }
        if (j == i) j = i + 1;
        printf("%d^%ld ", tape[i], j - i);
        i = j; count++;
    }
    if (i <= hi) printf("...");
    printf("\n");
    return 0;
}
