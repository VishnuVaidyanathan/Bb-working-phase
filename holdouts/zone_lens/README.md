# The zone lens: digit counts as a fingerprint of the engine (19 Dec 2026)

Mithra's notebook, step 3. Question being worked on: can we design, through the
transcript, a 7-state machine bigger than all the known BB(7) machines?
Status of every statement below: observed, unless marked otherwise.

## What was read first (other people's work, credited)

Jeff Ketchersid's two public repositories, `jeff8765/busy-beaver` and
`jeff8765/busy-beaver-notebook`. Nothing of his is copied here; these are his
results in our words.

1. Where the December champion came from. It was already in the June 2026
   list of undecided 7-state machines (line 16,798,515 of 16,949,557). His
   heavy scans missed it twice. A small new test found it: 300,000 plain steps
   per machine and a simple question about the edge of the tape
   (`frontier.cpp`). So the champion was found by a new lens on an old list,
   not by design and not by more computing.
2. That test was run on a pool of 157,411 machines, not on all 16.9 million.
3. What one more level costs. With one extra state the same engine goes from
   f_(omega+1)(30) to f_(omega+1) applied five times to 273 (his 8-state
   entry). The extra state replaces the halt by a test that lets the engine
   start again. In 7 states this engine has no spare wire for that: 12 wires
   are the counters, one is used only at the tail, one is the halt.
4. One-wire changes. His bigger 8-state machines did come from changing one
   wire, but always the halt wire or the wire next to it, never an engine wire.

## The lens

One digit per step, digit = 2*state + symbol. Run a machine from a blank tape
and count each digit at S/16, S/4 and S steps. Sort each digit into a zone:

| zone | meaning |
|---|---|
| filler | count grows like the steps |
| river | count grows like the square root of the steps |
| rare | still fires, but the count hardly grows |
| asleep | fired early, then silent for the last 15/16 of the run |
| never | not used |

This is Vishnu's zone picture of 19 Nov 2026, made into a measurement.
The profile (how many digits in each zone) does not change when states are
renamed or the tape is mirrored.

Known machines at S = 16,000,000:

| machine | filler / river / rare / asleep / never |
|---|---|
| December champion (Ketchersid) | 7 / 4 / 1 / 1 / 1 |
| his 0LE neighbour | 7 / 4 / 1 / 1 / 1 |
| Hokanson | 4 / 4 / 5 / 0 / 1 |
| November champion (Ketchersid) | 2 / 8 / 3 / 0 / 1 |
| Kropitz K1 | 6 / 7 / 0 / 0 / 1 |

In the December champion the asleep digit is `1` (A1): 10 firings, all in the
first 1,033 steps. It is the one wire his counter rules never use.

## Test on labelled machines

Jeff's notebook has 1,063 seven-state candidates that had already passed his
screens, with his verdicts. All 1,063 were run for 16,000,000 steps (none halts).

* They fall into 98 different profiles.
* The champion's profile 7/4/1/1/1 is met by exactly 5 of the 1,063:
  the four starts of the champion's graph that are in his list, and
  `1RB1RG_1LC0RA_---0LD_0LE1LB_1LF1LD_1LG0RB_1LA0RG`, which is the same graph
  with one wire changed (his "graph 1"). No other machine has it.
* The same 5 come out at S = 4,000,000. At S = 1,000,000 the profile is not
  settled yet and the wrong machines come out. So about 4 million steps are needed.

What this shows: the profile recognises an engine we already know, sharply.
What it does not show: that it can find an engine nobody knows. That is untested.

## A thought on "changing one wire never works"

Both things seem true. Changing a filler or river wire breaks the engine, so
it never works. Changing an asleep wire leaves the engine alone and only
changes the rare deep event; that is what 0LE is. Tested here: with A1 changed
in all 28 ways, 25 of the tables are still in the same engine after 100 million
steps. It keeps the engine; it does not make it bigger (0LE is smaller).
This scan broke the handover rule and is kept only as this one observation.

## Step 4 (19 Dec 2026, night): the whole June list through the lens

List: `undecided_06.06.2026_16,949,557.txt.gz` from the public BB(7) holdout
archive (the bbchallenge community's list; link in Jeff Ketchersid's notebook).
Size 102,045,721 bytes, SHA-256 a203403e...6eed78b0, both as his notebook states.
The list itself is not in this repository.

| stage | machines | steps each | kept |
|---|---|---|---|
| 1. a digit in each of the four zones | 16,949,557 (all) | 64,000 | 198,326 |
| 2. profile 7/4/1/1/1 | 198,326 | 4,000,000 | 2,424 |
| 3. profile 7/4/1/1/1 again | 2,424 | 16,000,000 | 1,932 |

No machine halted in any stage. About 2 hours on 2 cores in all.
Stage 1 keeps all 5 family members that were known beforehand; it was tuned on
them, so it is a screen for machines shaped like the champion, not for every
kind of big machine (it keeps only 2 of the 29 wiki top halters).

Result 1. A finer fingerprint (the size of each filler and river digit, as a
share of the steps and of their square root) picks out the champion's family
exactly: 44 machines in the whole list are the champion's graph with no wire or
one wire changed (`family_44.tsv`; checked by trying every renaming and the
mirror). Every other machine among the nearest 150 is 7 or more wires away.
So nowhere in the 16.9 million is there a different table running this engine.
28 of the 44 are in the pool Jeff screened; 16 are not. Whether he has looked
at those 16 since, we do not know. Their fate is not known to us.

Result 2. The other 1,888 machines with the same coarse profile fall into
about 290 groups by the finer fingerprint (`profile_7_4_1_1_1_at_16M.tsv`).
Almost none are in Jeff's pool. The first one opened by hand,
`1RB0RG_1LC1RE_1LA1LD_1LC1LC_1RE0RF_1LG1RF_---0LC`, is a solid block of ones
with one hole moving through it: not a nested list, not deep by the look of it.
So the same counts do not mean the same kind of machine.

What step 4 says about the lens: counts recognise an engine very sharply once
we know it. Counts alone do not tell a deep machine from a shallow one. The
depth is in the order of the digits (the words), not in how many there are.

## Not done

* The 290 groups have not been read one by one. Only one was opened.
* The lens has not yet used words (digits in order). That is the next thing to try.
* No new machine has been found.

## Tools

`zones.c` (counts), `zone_read.py` (zones and profile), `stage1.c` and `run_chunk.sh` (first stage over the whole list).
`gcc -O3 -o zones zones.c ; ./zones LIST 16000000 > out.tsv ; python3 zone_read.py out.tsv`
