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

## Not done

* The full June list has not been screened with this lens (16.9 million tables;
  about 85 core-hours at 4 million steps each).
* No new machine has been found.

## Tools

`zones.c` (counts), `zone_read.py` (zones and profile).
`gcc -O3 -o zones zones.c ; ./zones LIST 16000000 > out.tsv ; python3 zone_read.py out.tsv`
