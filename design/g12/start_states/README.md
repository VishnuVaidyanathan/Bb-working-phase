# Mithra's notebook — the open question

Question (started 19 Dec 2026, 20:44 IST):
What other boot lists does the December BB(7) champion's grammar allow, and can
any 7-state table reach one from a blank tape?

Machine: `1RB1RG_1RC0LB_1LD1LB_1RE0LC_1RZ0RF_0RG1RD_1RA1RF`, found by Jeff Ketchersid.
Reading terms are from Vishnu's notes, `Bb-working-phase/design/g12/README.md`.

## Step 1 (19 Dec 2026) — the same table started in each state, blank tape

Tools, in this folder: `tm.c` (plain run), `boot.py` (tape at the first clean drain start:
state G on 0, left side `1 00 10 10`). Written fresh for this check, not the other tools of this repo.
Run: `python3 boot.py TABLE 300000` and `./tm TABLE B 2000000000`.

| start | first clean drain start | list | tail | tail units (Jeff's count) |
|---|---|---|---|---|
| A (the champion) | step 1,777 | 5 4 4 4 4 4 2 | `10 110 10 110 10 110 1` | 3 |
| F | step 1,777 | same | same | 3 |
| G | step 1,776 | same | same | 3 |
| C | step 1,670 | same | `10 110 10 110 1` | 2 |
| B | step 1,573 | same | `10 110 1` | 1 |
| D | halts at step 2 | | | |
| E | halts at step 1 | | | |

Status: observed. B, C, F, G do not halt within 2,000,000,000 plain steps.

What it says:
* F and G fall into the champion's own run. Nothing new there.
* B and C give the SAME list with a SHORTER tail (1 and 2 units instead of 3).
  Each is a different 7-state machine after renaming the states.
* So the tapes with tail j = 0 and j = 1 in the g12 notes, set aside there as
  "not natural shapes", are natural for these two machines.

What it does not say: whether B or C halts, and how big. Not known.
Guess (only a guess): a shorter tail means a smaller run, not a bigger one.
The tail grows from 3 to 13 units in the champion's run, per Jeff's write-up.

Next step: read Jeff's fold rule (his TRANSFERS.md) and work out the fate of
the list `5 4 4 4 4 4 2` with a tail of 1 and of 2 units.
Also unknown: whether Jeff or the Discord already looked at these two.
