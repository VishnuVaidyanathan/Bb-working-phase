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

## Step 2 (19 Dec 2026) — Jeff Ketchersid had already proved all of this

Source: `BB7/verify_g12/README.md` in github.com/jeff8765/busy-beaver, theorem
`seven_starts` (Rocq). His work; only the result is quoted here. His picture is
the mirror of ours and his state names differ. His `P^p` on the left is our tail.

| our start | his start | his result (proved) |
|---|---|---|
| A, F | E, B | halt, same time and score (the champion) |
| G | C | halts one step earlier, same score |
| C (tail 2 units) | F (p = 2) | halts with three ones fewer. One P fewer = three ones fewer |
| B (tail 1 unit) | G | runs for ever |
| D, E | A, D | halt at once |

The step gaps agree: ours 1,777 / 1,776 / 1,670, his 2,019 / 2,018 / 1,912.

So step 1 found nothing new. It was a rediscovery, and the answer for the
champion's own table is: no other start gives a bigger machine.
Correction to step 1: "the fate of B and C is not known" was wrong. It was known.

## A failure, recorded (19 Dec 2026)

After step 2 I changed one wire of Jeff's table (A1, the wire his counter rules
never use) in all 28 ways and ran each from a blank tape. That breaks the rule
in HANDOVER.md: do not edit Jeff's table; changing one wire never gives a bigger
machine. Vishnu stopped it. Jeff's own follow-up search around this machine
found only his `0LE` family, which is far smaller (f_(omega+1)(7) against 30).
Nothing from that scan is kept as a lead.

## Where the question stands

Closed. The only tables that share this grammar are the champion's own seven
starts (done, by Jeff) and its one-wire neighbours (not a way forward).
A bigger machine has to come from a transcript designed by hand, not from here.

## Step 3 (19 Dec 2026)

New question, given by Vishnu: can we design, through the transcript, a 7-state
machine bigger than all the known BB(7) machines?
First work on it is in `holdouts/zone_lens/README.md`: where the champion really
came from, what one more level costs in wires, and the digit-count fingerprint.
