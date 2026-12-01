# Fold: every drag as one jump

- `r.c` runs Jeff Ketchersid's machine with each filler run (3, 9, b) taken as one jump. Checked digit for digit against a plain run (862,559 digits).
- `fold.c LIMIT < tables` does the same for any table (a filler = a wire that points to its own state) and reports, for each digit, whether the gaps between its firings multiply.
- Blind spot: Pavel Kropitz's machine has two-digit fillers and fails this test.

## Results (26 Nov)

- BB5 champion (Marxen & Buntrock): 47,176,870 steps fold to 55,118 digits; rounds of `0 2 4 6`, then about 5/3 as many `1 5 9`.
- Jeff: tape at each visit to G is `1 0 [G] 0 1^n 00 1^m 0000 (1100)^k 1`; n -> 3n+6, m -> m-2, k -> k-1 when m runs out (observed, not proved).
- 84-start search, 5,577 tables with a laying of 100+ repeats (`top5577_fold.txt`): 6 halt, 282 run away, 2 too wide, 4,966 no growing digit, 321 grow.
- The 321 through Shawn Ligocki's Quick_Sim, 10 s each (`grow321_quicksim.txt`): 113 proved to run forever, 208 still running with only level 1 rules (188 with a tape of 10^4,000 to 10^13,000 ones, 20 not yet growing). None above level 1. No machine bigger than Jeff's.

## Pavel Kropitz's November 2026 champion (30 Nov)

`1RB0LC_1LC1RA_1RE0LD_0RB0LG_1RF0RC_1LG1RZ_0LC1RB` (bbchallenge wiki, BB(7) page: found by Pavel Kropitz, bound above f_w2(2^^^4)).

- Drags are several digits long: `0 3` (right), `2 5 7 d` (left), `4 9` (right). `fold.c` cannot see them.
- `fold2.c TABLE OFFSET MACROSTEPS FROM TO` cuts the tape in blocks of 2 cells and jumps a drag over equal blocks. Offset 1 is the one that works here. Checked: tape at the 1,986th firing of F0 equals a plain run.
- Tape at firings of F0 (observed, not proved): `11 01 11^4 01^a 11^2 01^b 11^2 01^m 11 01 11 A> 01^n`.
  m goes down by 1 while n goes up by 2; when m is used up, n has doubled and b has gone down by 4. a waits behind b.

### Wall-and-fuel model (30 Nov)

`model.py` holds the rules; `hand.py` starts the real machine from small hand tapes (6th argument of `fold2`) and compares.
Tape at the start of each doubling: `11 01 W0 X0 W1 X1 ... X(j-1) Wj 01 11 A>` (W = run of `11` blocks, a wall; X = run of `01` blocks, a fuel).

- Last wall 3 or more: last fuel loses 4, a new fuel of 8 is laid, last wall loses 2.
- Last wall 1: the fuel left of the last one loses 4, the last fuel m becomes 2m+8, the wall between them (S) becomes 2 and the last wall becomes S-1. A fuel that reaches 0 disappears and its two walls join.
- Tested: the model gives all 60 doublings of the real run (to visit 27,524,855 of F) and every line of 10 hand tapes for as long as it applies.
- When one fuel is left (`wS m w1`) the model stops. The real machine then writes `10` blocks: `01 10^4 11 10^(2m+1) 11^(S+5) 01 11 A>` (seen on 7 hand tapes). The block cut of `fold2` no longer fits after that, so the next phase is not read yet.

### Shifted cut, next phase and halt (30 Nov, later)

- `fold2` now shifts its block cut by one cell when the jumps stop paying (head stays on the same cell). Checked: same tape at the 1,986th firing of F0 from either starting cut.
- The `10` blocks seen after a stack is fully burnt are the same walls and fuels, one cell over. Hand tape `w2 8 w1` restarts as `w2 6 w2 4 w2 4 w2 4 w2 4 w2 4 w4 36 w2 248 w1`: same grammar, deeper stack.
- Halt on hand tapes `11 01 11^2 01^a 11^2 01^m 11^k 01 11 A>` (a = 1..10, 12; m = 8..11; k = 1, 3; 3 million macro steps each): 28 of 88 halt. With k = 1 every a = 2, 6, 10 halts and no other a does: a fuel that leaves 2 when divided by 4 is burnt down to 2 and the machine halts. Not yet followed in the real run.

### Wire test (1 Dec)

`wires.py LIMIT` changes each of the 13 working wires of Pavel Kropitz's champion in all 27 ways (351 machines) and compares the first 36 doublings (`wires_out.txt`).

- No changed machine gives the same grammar: no wire is free.
- 31 changed machines still ran fast in the fold. In Shawn Ligocki's Quick_Sim (6 s each): 29 proved infinite, 1 plain level 1, and 1 at level 2: F0 = `1RA`, which is Pavel Kropitz's own third machine.
- The "fast in the fold" column is a weak signal: plain bouncers also score high there.

### Search by fold (1 Dec)

- `fold3.c LIMIT MARGIN < tables`: batch fold. Keeps a table when it is still running and its drags really jump.
- Pilot (`c15/pilot20_*`): 130,144 tables grown from the first 20 digits of Pavel Kropitz's champion; 404 kept; Quick_Sim (4 s): 380 infinite, 22 no verdict, 2 at level 2 = the champion and its mirror image.
- `run_c15.sh`: the same on the 68.8 million tables grown from the first 15 digits, split by the 16th digit (`c15/<digit>.keep`, `.sum`).
- A first idea, "three big blocks side by side", was dropped: it does not tell the champion from Jeff Ketchersid's machine.
- Limit: blocks of 2 cells only.
