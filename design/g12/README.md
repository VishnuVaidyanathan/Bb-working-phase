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
