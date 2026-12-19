/* gaps.c  TABLE STEPS RARE RIVER
   The word lens, first try.  Digits are 0..9 a b c d (digit = 2*state + symbol).
   Each time the RARE digit fires, print how many times the RIVER digit fired
   since the RARE digit fired last.  The row of numbers shows what the rare
   event is counting: steady growth, or growth with resets (a counter over a
   counter).
   Build: gcc -O3 -march=native -o gaps gaps.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TAPE (1L << 26)
static unsigned char tape[TAPE];

static int dig(char c) { return c <= '9' ? c - '0' : c - 'a' + 10; }

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: gaps TABLE STEPS RARE RIVER\n"); return 2; }
    const char *p = argv[1];
    long long S = atoll(argv[2]);
    int rare = dig(argv[3][0]), river = dig(argv[4][0]);
    int wr[8][2], mv[8][2], nx[8][2], ns = 0;
    while (*p && ns < 8) {
        for (int s = 0; s < 2; s++) {
            if (p[0] == '-' || p[2] == 'Z') { wr[ns][s] = 1; mv[ns][s] = 1; nx[ns][s] = -1; }
            else { wr[ns][s] = p[0] - '0'; mv[ns][s] = (p[1] == 'R') ? 1 : -1; nx[ns][s] = p[2] - 'A'; }
            p += 3;
        }
        ns++;
        if (*p == '_') p++;
    }
    long pos = TAPE / 2;
    int st = 0;
    long long step = 0, since = 0, n = 0;
    while (step < S) {
        int sy = tape[pos], d = 2 * st + sy;
        step++;
        if (d == river) since++;
        if (d == rare) { printf("%lld ", since); since = 0; n++; }
        int nxt = nx[st][sy];
        if (nxt < 0) { printf("HALT "); break; }
        tape[pos] = wr[st][sy];
        pos += mv[st][sy];
        st = nxt;
        if (pos <= 1 || pos >= TAPE - 2) { printf("EDGE "); break; }
    }
    printf("\n(%lld firings of the rare digit in %lld steps; %lld river firings since the last)\n", n, step, since);
    return 0;
}
