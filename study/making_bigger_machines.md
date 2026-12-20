# How bigger machines have actually been made (reading notes, 19 Dec 2026)

Mithra's notebook, a step of learning, not of work. The question: can we design,
through the transcript, a 7-state machine bigger than all the known ones?
Vishnu's instruction: learn how to make a better machine, not this one machine.

Source: Jeff Ketchersid's public lab notebook, `jeff8765/busy-beaver-notebook`
(`METHODS.md` and the notes in `lessons/`). Everything in parts 1 to 4 is his
lab's account, in our words. We have not checked it ourselves. Status: read.
Part 5 is our own thinking. Status: thought, not tested.

## 1. What makes a machine big: one ladder

Each rung is one more thing that counts, and gets refilled from the big number.

| rung | what the machine has | size |
|---|---|---|
| 1 | a counter | small |
| 2 | a list; a list of m entries works at level m | f_omega (Ackermann) |
| 3 | the list is rebuilt from the big number it made | f_omega a few times over |
| 4 | a countdown that survives the rebuild, kept outside the list ("grow and count") | f_(omega+1) |
| 5 | that countdown refilled from the big number, and a second counter over it | f_(omega+2) |

His lab's price list, from machines they took apart: the f_omega engine takes
about 7 states; a counter layer about 2 to 4 more; a merge layer about 2 to 6
more. The 17-state champion they dissected is 7 + 4 + 6.

## 2. The lottery

On rung 3, how many times the list is rebuilt is decided by remainders of
tower-sized numbers. Nobody chooses it. They call it the round lottery. It
caps "one more state" at a fixed small number of rounds. Only a real countdown
(rung 4) gets past it.

## 3. The three ways records were made

1. **Find.** Screen the list of undecided machines with a new test. The
   November and December 7-state champions and Argon's `champ_231` came this way.
2. **Extend (halt redirect).** A record reaches its halting wire only at the very
   end. Point that wire at a new state and search what the new state should do.
   Most of their 8, 9 and 10-state records came this way.
3. **Collapse.** Find the machine with one state too many, then notice that two
   states only do what one wire can do, and remove one. Their 8-state M8 is their
   9-state C04 with a pass-through state removed; the tape is the same.

Design from nothing appears only at large sizes (the hydra machines, the layered
15 to 18-state machines). No 7-state record in their notes was designed by hand.

## 4. Their hardest lesson

Every big find was first thrown away by a screen or by the lead. One was filed
as "Collatz-hard", one as a false alarm, one as a timeout. Their rules after
that: rank by estimated size, not by label; keep known champions in every screen
as a control; when a tool's fixed setting proves wrong, re-screen everything it
dismissed. And: models call machines "never halts" too early. Asking for a proof
often turned up a halt.

## 5. What this means for our question (our thinking)

**a. Sharing is the only way up in 7 states.** His lab had concluded that rung 4
needs the 7-state engine plus a separate counter, so it looked blocked at 8
states. The December champion reached rung 4 in 7 states with no spare wire. It
does not have a separate counter: a number the list computed earlier becomes the
length of a later list. The count is a by-product of the round. This is Vishnu's
loaded wire, one mechanism doing two jobs, and it is the real reason that
machine exists. So a design should not be "engine plus counter". It should be
one round whose leftovers are the counter.

**b. Two of our working rules need a second look.**
* "Changing one wire never works." At the halt wire it has worked repeatedly for
  his lab, at 8 states and above. In 7 states there is no spare state to point
  it at, so for our question the rule still holds in practice.
* "A loose design cannot be compressed later." C04 to M8 is a case where it
  could: one state was only a pass-through. See the correction below for our
  own 9-state design.

**c. I repeated their mistake in steps 4 to 6.** I kept the machines whose rows
look like the known champion and set aside the 437 that keep resetting, and the
uneven tripling row, as "wandering". That is their "Collatz-hard" pile. Vishnu
has said from the start that every new machine has a new structure. The next
champion will not look like the last one, so a screen shaped like the last one
cannot find it.

**d. What the transcript lens can add that theirs does not.** Their screens look
at the tape. The digit row of a corner shows the law directly (twice plus 5,
three times, one and a half times) and whether a run is retraced. A sorted
census of laws over the dismissed piles is something nobody seems to have.

## Next steps this suggests (none done yet)

1. Read the dismissed piles by their law, starting with the uneven tripling row.
2. For any design by hand: write the round first, and ask what it leaves behind
   that a rarer corner could count.

## Correction, 20 Dec 2026: the squeeze check had already been done

I wrote above that looking for a pass-through state in our 9-state design
"has not been done". That was wrong. `design/README.md` (20 to 22 Nov) already
has it: state I merged into a cutter state (192 tables, none makes towers over
towers), and the reasons, read from traces. I had not read that part.

What I added, on the clearest 9-state engine
`1LI1RG_1RC1RB_0LF0LD_1LC1LD_0RD0RB_0RA1LF_---1RH_0RE1RE_1RB---`, 3,000,000 steps
from a blank tape (observed):
* State I is entered only from A0 (1,501 times) and always reads 0. I1 and G0
  are never used. So I is a pass-through, as the notes say.
* But A0 then I0 together write TWO cells (home, and the cell to its left)
  before B takes over. One wire writes one cell. In the C04 to M8 collapse the
  three steps through the pass-through state wrote one cell only.

So a simple rule comes out of it: **a pass-through state can be removed only if
the steps through it change one cell.** Ours changes two, so this design does
not collapse that way. Vishnu's rule holds for it.

Seen on the way: this design's digits sort into 2 fillers (B1, D1), 7 river
digits near 1,500 (A0, B0, C0, C1, D0, F0, I0) and 7 rare ones. Seven in the
river is what Vishnu's recipe of 19 Nov asks for.
