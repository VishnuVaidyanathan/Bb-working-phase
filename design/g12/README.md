# Reading Jeff Ketchersid's December 2026 BB(7) champion

Machine: `1RB1RG_1RC0LB_1LD1LB_1RE0LC_1RZ0RF_0RG1RD_1RA1RF`, found by Jeff Ketchersid
(15 Dec 2026; wiki bound f_(omega+1)(30)). His own write-up and Coq proof are in his repository;
this folder is our own reading from the transcript and the tape. Work in progress (17 Dec 2026).

Digits: A0=0 A1=1 B0=2 B1=3 C0=4 C1=5 D0=6 D1=7 E0=8 E1=9 F0=a F1=b G0=c G1=d.

## Proved from the table
* E is entered only from D0, and D only from C0 (going left) or F1 (going right).
  After `4 6` the head steps back onto the 1 that C0 just wrote, so `4 6` is always followed by `9`.
  So the halt is `b 6 8`: F on a 1 with `0 0` to its right.

## Observed on the real run (3.3 billion steps) and tested on hand tapes
After a 1,777-step boot the tape is `1 00 (10)^a [G] 00 (10)^c1 00 (10)^x2 00 (10)^x3 ... tail`.
A snapshot is taken each time a = 2 ("drain start"). `real_run_drain_starts.txt` has the 23 real ones.

Number model (`model.py`), one step per snapshot, list `[c1, x2, x3, ...]`:
* tick(u, v): if v >= 1 then v-1; if v = 0 then (u-1, M).  M is the cell pattern `11 01`.
* x3 is a number: c1 -> 2*c1+5 and tick(x2, x3).
* x3 is M: let the run of (number, M) pairs from x2 be p1..pk. New list is
  `[5] + [4]*(k-1) + [2*c1+4] + [p1-1 .. pk-1] + tick(next pair) + rest`.

Test (`cmp.py 2 80 12`): 787 snapshots on random hand tapes; 21 differ. All 21 are of two kinds not yet modelled:
a number 1 in front of M, and the end of the list (the tail `00 00 10 1101 01 1010 1101`).

## Not done yet
* the tail rule (what happens when the last countdown is used up)
* the case "1 M"
* the halt, and the size of the final number

## The tail (observed on small hand tapes of the natural shape, 17 Dec 2026)
In 3-cell reading the tail is `10 (110 10)^j 110 1`; the boot leaves j = 2.
When the last countdown of the list is used up, the tail acts in two stages:
1. first touch: `(c1, 3, M | tail)` -> `(5, 4, 4, X | tail*)` with X = 2*c1 + 6;
2. when the countdown under X is used up, X-1 is turned into fresh 4s:
   * j >= 1: five units of X are used, eight 4s are written, `X-6, 2` is left at the end, and j goes down by 1
     (tried j = 3, 2, 1: same shape);
   * j = 0: all of X is used: the new list has X - 2 fresh 4s (tried X = 20, 24, 28, 36: 18, 22, 26, 34 fours).
So at j = 0 the length of the list is set by a number. Not yet read: what follows the j = 0 list, and the halt.

## Round level (every G0 firing), 17 Dec 2026, observed
`rounds.py "tokens" N` prints both sides. Left side is a stack: `1 00` then runs of `10` and the unit X = `111011`, with `00` walls.
* drain: `a | n, rest` -> `a+2 | n-1, rest`
* pour (three rounds): `a | 0, p, q, rest` -> `a+1 X _ 2 | q, rest` -> `X _ a | 5, q-1, rest` -> `2 | 2a-1, p, q-1, rest`.
  With a = 2 + 2*c1 this is c1 -> 2*c1 + 5 = D(c1).
* clearing one mark takes five rounds; numbers are carried to the left stack and back.

## Tail, more exactly (observed)
T_j = `10 (110 10)^j 110 1`; plug Q = `0101 000`.
* first touch: `(c1, 3, M | 00 T_j)` -> `(5, 4, 4, X | 00 00 Q T_j)`, X = 2*c1 + 6
* tick on X: `(X | 00 00 Q T_j)` -> `(X-1, M Q T_j)`
* fire, j >= 1: `(c1, p-1, M, X-1, M Q T_j)` -> `(5, 4^8, 2*c1+4, p-2, X-6, 2 | 00 00 00 T_(j-1))`
* fire, j = 0: -> `(5, 4^(X-2), 2*c1+4, p | 00^4 0 T_0)`; T_0 is still there.
After j = 0 the run of walls in front of T_0 behaves like one more counter, and the list is rebuilt again and again
(see the three small runs of 17 Dec: `_ 5 _ 4 _ 2 _ _ _ _ r0101101` and two more). Not yet read into rules.
The halt (`b 6 8`, F on `1 0 0`) has not been reached on any tape of the natural shape.

## Layer-by-layer compression (17 Dec 2026)
Method (Vishnu): compress one layer, call it a function, run again, find the next layer.
* `blk.py`  : exact simulator of the real table on blocks of 2 cells; a sweep over a run of equal blocks is one jump
  (layer 0). Checked against the plain run: same tapes and same step counts.
* `blk2.py` : adds
  - layer 1, the drain: `a | n` -> `a+2n | 0`;
  - layer 2, the pour repeated: `c1, p, q` -> `D^q(c1), p, 0`, D(x) = 2x+5;
  - a general loop jump (same state and tape shape three times with the same change in the counts).
  Test: 80 random hand tapes, 608 compressed snapshots all found in the exact run, 0 bad.
* `lin.py`  : numbers too big to write are kept as named atoms (N1, N2, ...) with their definitions.
  Caveat: comparing two different atoms assumes the newer is the bigger, which is not always true
  (N2 < N1 in the real run). So far comparisons are only against small numbers.

Real boot list `5 4 4 4 4 4 2` with two layers compressed: passes 2^632 and reaches
N1 = D^[a 192-digit number](5), then N3 = D^[4*N2+14](5) and so on, to the next wall:
a countdown of size 4*N1 that drops by 1 per reset. That is layer 3 (not yet compressed).
Run: `python3 blk2.py "_ 5 _ 4 _ 4 _ 4 _ 4 _ 4 _ 2 T" 60 2`

## Corners (17 Dec 2026): what writes the algebra
Fillers (drags), removed before reading: L = `4 7 5 2 5 3 3 2` (carries one `10` two pairs to the left through the left pile:
`01 01 10` -> `10 01 01`, proved by hand from the table), s = `4 7`, R = `a d`, J = `b 6 9` (`101` -> `110`, three cells right).
Corners:
* the fork after `c 0`: `3 3 3 2` = B finds a 1, one pair is taken from c1 (drain);  `2` = B finds 0, c1 is empty (pour or deeper).
* `4 6 9` = the bounce at the left end. Never the halt.
* J groups on the way right = walls crossed = how deep into the list this round goes.
  Counted on 2,400 rounds: take/0 walls 2,336; empty/1 wall 28; take/1 wall 28; empty/2 walls 5; take/2 walls 3.
* the halt `b 6 8` is a J that finds `1 0 0`: the last 1 of the tape.
* `5 2 5 3 3 3 3 2` = crossing the unit X on the left stack; `c 1` = only in the boot and in tail firings.
Use for compression: layer k = the rounds that cross at most k walls, between two rounds that cross more.
`corners2.py N "tokens"...` lists the distinct corner words.

## Layer 3 compressed (18 Dec 2026)
* layer 3, the reset repeated: `5, p, q, u, v` -> `5, E^(v-1)(p, q), u, 1`, with E(p, q) = (2*D^(q+1)(5)+4, p-2).
  Test: 60 hand tapes, 339 snapshots found in the layer-2 run, 0 bad (small v only; for huge v it is an extrapolation).
* unwritable numbers now carry their parity (D^q(c) is odd, first of E is even), so loops that shrink by 2 can be jumped.
Real boot list with three layers (`python3 blk2.py "_ 5 _ 4 _ 4 _ 4 _ 4 _ 4 _ 2 T" 90 3`), 17,767 macro steps:
* first layer-3 jump: E repeated 8*N1 - 11 times, N1 = half of (D^K(5)+5), K a 192-digit number;
* the whole first list is used up and the tail is touched for the first time: the list becomes
  `5 4 4 4 4 X ...` with the tail in its second form;
* the next wall is a countdown one place further right that drops by 1 per layer-3 block (layer 4).

## Layer k as one rule (18 Dec 2026)
`Meta` in `blk2.py`: at a drain start with c1 = 5, if the same tape shape is seen three times with exactly one
count going down by 1, everything to its right unchanged, and the counts to its left all huge with the same
parity, then that count is set to 1 and the huge counts to its left are replaced by new named numbers
"part i of BLOCKn^[k](...)".  This is an extrapolation, not a proof.
Check so far: on four hand tapes its snapshots agree in shape with the three-layer run up to the point
where the three-layer run can no longer follow; only one of the jumps checked had a small k.
With it the real boot list reaches the first tail firing (ten fresh 4s, tail goes from j = 2 to j = 1)
and keeps climbing; layers at positions 11 to 27 fire.
`long.py LOG SECONDS` runs it and logs every change of the tail; log in `runs/boot_all_layers.log`.

## Long run with all layers, 18 Dec 2026 (stopped by hand after 19 minutes; it had stalled)
`runs/boot_all_layers.log` (lines cut to 600 characters).  Model run: layers above 3 are extrapolated.
* event 163: first tail firing: ten fresh 4s, the list ends `... B _ 2` and then the tail.
* that last `2` then goes 2 -> 1 -> 0 -> mark, about 7 million simulator jumps each.
* after the mark, the machine starts writing groups `(10)^5 11 01` one after another: 15, 29, 50 of them and still growing.
  The simulator keeps each group as separate runs, so it slows down and never finishes.
Next thing to compress: a run of equal groups (a counted repeat of `5 M`), so that this writing phase is one jump.

## Groups compressed (18 Dec 2026)
* `gruns.py`: a counted repeat of a short sequence of runs, e.g. `(00 10^3 11 10 11)^n`, is ONE tape entry.
  The head crosses a whole row in one jump when one copy, with a few runs of context behind the head, gives back the
  same state and the same context (checked in a sandbox; exact).  Test `tgr.py`: 19 tapes, 47,076 rounds, 0 bad.
* loop jumps may now divide an unwritable number by a small power of two.  ASSUMPTION: every named number is
  divisible by that power (true for the D and E kinds, which are 5*2^q or 20*2^q with q huge; assumed for the BLOCK kind).
* the general layer rule now keeps the form (coefficients and constant) of each huge count instead of inventing a parity.
Real run from the saved point (`ckpt.py` makes it, `go.py` continues; log `runs/after_groups.log`):
* the writing phase is one jump.  Period: 6 rounds, +5 groups on the left, -16 on one huge count, +6 on a wall.
* result: the list becomes `5 (_ 4)^n ...` with n = 5*N8 - 18 fresh 4s, and a wall of 3*N8 - 2 in front of the tail,
  where N8 = half of (D^[2*N5-8](5)+5), N5 = half of (first of E^[8*N1-11](4, 48-digit number)+6),
  N1 = half of (D^[192-digit number](5)+5).
* the run then starts working through that row (256 general-layer jumps in 100 s) and is slow again:
  each fresh 4 used adds one more huge entry to the list, so the shape never repeats.
Still a model run above layer 3.  No halt seen.

## Using the row of fresh 4s (18 Dec 2026)
`top.py` continues from the saved point and logs each time the row `(_ 4)^n` loses one (log `runs/row_of_fours.log`).
* first 4 used after 220 s, second after 65 s more, third not within a further 9 minutes.
* each 4 used leaves the entries in front of the row longer and more mixed (big counts, marks, small 4 and 2),
  so no shape repeats and no jump fires.  The general layer rule was extended to count down a group row,
  but it never saw three equal shapes.
Conclusion: this layer cannot be compressed by watching for repeats.  It needs the rule itself:
how a list with one more layer is built from the list below it (the mark-carry rule, read as a recursion).

## The list model against the exact compressed run (18 Dec 2026)
`cmp2.py SEED N`: natural hand tapes (5, then pairs (p, q) with p in 2,4,6 and q in 0..3, natural tail), up to 80
snapshots each, model step compared with the exact run (layers 1-2 and groups only, all exact).
Seed 4, 260 tapes: 1,836 snapshots.  The model is right on all of them except 34, and all 34 have a 1 in front
of a mark ("dead mark").  153 runs stop where the tail is touched and 107 where numbers pass the writing limit.
So the list rules are:
* pour: c1 -> 2*c1+5, countdown x3 - 1
* tick(u, v): v-1, or at v = 0: (u-1, mark)
* clear: marks on p1..pk -> 5, 4^(k-1), 2*c1+4, p1-1, ..., pk-1, then tick the next pair
Open: the dead mark.  It is natural (a fresh 4 that has been used twice becomes 2, then 1 with a mark) and it is
where extra fresh 4s come from: one dead mark gives `5 4 4 2*c1+2 ...`, a live and a dead one give `5 4 4 4 ...`.
What it does to the entries on its right depends on their sizes; the cases seen are in `runs/dead_mark_cases.txt`.

## Check against the finder's write-up (18 Dec 2026)
Source: Jeff Ketchersid, `BB7/verify_g12/README.md` and `BB7/TRANSFERS.md` in github.com/jeff8765/busy-beaver
(Rocq proof; read from a copy of that folder).  His work, credited to him; nothing of his is copied into this repo
beyond the formulas quoted here for comparison.
Letters (his picture is the mirror image of ours): X = `10`, Y = `00`, Z = `110`, W = ZZ, P = XZ.
* his first clean tape `P^3 X YY X^2 (Y X^4)^5 YY X^12` = our boot list `5 4 4 4 4 4 2` after its first drain
  (left pile 12), with a tail of 3 units.
* his f_0(x) = 2x+6 is our pour D(x) = 2x+5 in his units.
* his one-pair result `(e-2)` followed by `(n+8)*2^(u+1) - 6`, with n = 12, is `40*2^u - 6`: exactly our
  E(p, q) = (40*2^q - 6, p-2), found independently on 17 Dec.  Our q is his u, our p is his e.
* his general layer:  B_1(m) = 20*2^(m+1) - 8,   B_j(m) = B_(j-1)^[m/2](6) - 2.
  A list with j pairs applies level j.  This is the "layer k as one rule" we were approximating by extrapolation.
* his "fold" (zero tail, odd h) is our tail firing: an entry computed earlier becomes the new list length.
* the whole run has 57 folds (481 checked blocks); the terminal list is above 29 iterations of f_omega and one more
  is inside the first counter, hence f_(omega+1)(30).
* halt: fixed word at the tail end, last twelve bits `100000110110`, seven moves to the missing rule.
Correction to our notes above: the tail count does not go down to 0; it goes from 3 to 13 over the run.
Our small tapes with tails of 0 and 1 units were not natural shapes.
