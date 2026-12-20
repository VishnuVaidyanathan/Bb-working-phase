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

(Part a is corrected in the "Second reading" section at the end.)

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

## Second reading, 20 Dec 2026: Vishnu's own design notes (`design/README.md`)

Read from top to bottom, which I should have done before proposing anything.
Status of this section: thought, not tested.

**What is already built there (his results, his words for them):**
a row of stores that works at every depth with one wire; the gate as a leftover
seen by a river wire; "the cut's divisor must not divide the growth"; the start
state as a free entry point; stores of 3 because a cut into 2 has only two
endings; the power halt; towers over towers with a halt in 10 states, then in
9 states from a blank tape with no boot state; and the count showing that this
engine does not fit 8 states.

**The same thing in the ladder of part 1:**

| his notes | the ladder |
|---|---|
| a row of stores, one level per store | rung 2, the list |
| the block at the end of a row becomes the next row | rung 3, the list rebuilt from its own number |
| the class of the row end (block mod 12) decides halt or next row | the lottery |
| the two-step map: one long row survives, the next halts | the lottery with 2 rounds |
| round K one more than a multiple of the store size: the leftover goes up by 1 each row | a real countdown, but at most (store size - 1) rows long |

So he reached rung 3 by design, and met the lottery by himself. Jeff's lab
states the same wall as a law: on rung 3 the number of rounds is a fixed small
number set by remainders.

**A correction to part 5a.** I wrote that the December champion reached rung 4
with no spare wire. I cannot support that. Its size, f_(omega+1)(30), is by
Jeff's own description about 30 rounds of f_omega: 57 folds, each case checked
one by one in his proof. That reads as rung 3 with a long lottery, not as a
countdown. Whether anything in it truly counts down, I do not know. The 10-state
machine n1 in his notes is the true rung 4 (a parked counter of about 12B rounds).

**What this changes for the design question.**
At 7 states the known champions are all rung 3. They differ in how many rounds
the lottery lasts before the halting class comes up: Kropitz about 3, Hokanson
about 4, the December champion about 30, our 9-state design 1.
So "a bigger 7-state machine" most likely means: the same rung, a longer path
to the halting class. Not a new rung.

Our clock (round K = 1 more than a multiple of m) buys rows one at a time, and
each extra row needs a bigger store, so more states. That is a path whose length
is paid for in wires. The champions get a long path from a fixed small table.
What their path is made of, in our terms (which number, taken mod what, mapped
to what), is not something we have read yet for any of them.

**The step this points to** (not done): for each of a few machines, ours and
theirs, write the class map in our own language: the class at a row end, and
the class of the row that follows. Then compare the path lengths and ask what
kind of map gives a long path from few wires. This is the "what it costs to
halt" arithmetic of the 23 Nov note, done across machines instead of on one.

## The class map, first step (20 Dec 2026): a ceiling on the number of rounds

Status: argued on paper, with two checks against data. Not proved.

**The argument.** Suppose that, once rows are long, the class of a row's end
depends only on the class of the row before it. Then the classes form a walk on
a finite set. The machine halts when the walk steps on the halting class. A walk
that comes back to a class it has seen goes round for ever. So before halting,
every class is visited at most once:

    rounds  <=  (number of classes the halt test can tell apart) - 1

**Check 1, our own engine.** `design/README.md`, 21 Nov, engine A: three classes
(end block mod 3), map 0 -> 2 -> 1, and 1 halts. That is 2 rounds, the most a
three-class map can give. So engine A is already as long as its own arithmetic
allows. A cleverer table would not help it. Only more classes would.

**Check 2, the December champion.** Jeff Ketchersid's route data for its 57
folds (`GRouteData.v` in his proof; 481 passes, 240 of them with a recurrence)
carries numbers 1, 2, 3, 4, 5, 6, 8, 10, 16, 20 and 40 in the place where a
modulus would stand. Their least common multiple is 240. I have not worked
through what each field means, so "modulus" is my reading. If it is right,
that machine's lottery walks in a space of a few hundred classes, and 57
rounds fit under the ceiling.

**What it says about making a better machine.**
* On this rung, the number of rounds is bought with classes, not with states
  directly. The question for a design is: how many classes can the halt tell
  apart, per wire?
* One leftover, taken mod the store size m, gives m classes and costs about m
  states (the cut is a loop of m). Classes grow like the wires: slow.
* Two leftovers that both matter, mod 3 and mod 4 say, give 12 classes for the
  price of two small loops. Classes multiply while wires add. The champion's
  numbers (16, 3, 5) look like that: several small moduli at once.
* So the design target, in our own words: a row end whose fate depends on two
  or three small leftovers together, each seen by a wire the engine already
  has, with a map between classes that does not close into a short ring.
* A true countdown is the far end of the same line: a class space with no
  ceiling.

**Not done.** The class maps of Kropitz's and Hokanson's machines; a real
reading of the champion's route data; any table.

## The class map, second step (20 Dec 2026): the ceiling on our own 923 tables

Data: `design/squeeze/round4_store3_9_states_3888_alive_test.txt` (made on
22 Nov by `calc/learn2.py --life`): the nine-state family with round +4, stores
of 3 and three cut endings. 923 of the 3,888 tables have a class map
(class = end block mod 12). Nothing new was run; the saved maps were read.
Status: read off our own saved data. The maps themselves were "tested by our
arithmetic only" when they were made.

| what was asked | answer |
|---|---|
| longest chain of long rows before a halt, over all 923 | 2 rows (152 tables); 1 row (491); never halts (280) |
| any table with 3 or more | none |
| maps that depend only on the class mod 3 | 923 of 923 |
| class of a long row's end, mod 4 | always 3 (all 5,904 entries: the ends are 3, 7 or 11) |

So the twelve classes are really three. The part of the class that would come
from mod 4 never moves: every long row ends 3 mod 4. With three live classes
the ceiling is 2 rounds, 152 tables reach it, and none passes it.
The ceiling of the first step holds on every table of this family.

**Why the mod 4 part is frozen (likely reason, not proved):** the round adds 4.
It is the rule of layout 2 again, "the divisor must not divide the growth",
now for the second leftover: 4 divides the round, so that leftover is dead.

**What this gives the design, in one line:** this family cannot be made longer
by any choice of wires. A longer chain needs a second leftover that moves:
a round that is 1 more than a multiple of 3 (so the first clock still ticks)
and is not a multiple of the second number.

**Not done:** trying such a round by arithmetic (`design/stackgen.py` has the
open numbers K, m and the halting leftover) before any table is looked for.

## The class map, third step (20 Dec 2026): can the 7-state stack get a second dial? No.

Question: in our 7-state stack (round +3, stores of 2), is there a second
leftover that moves from row to row, without new wires?
Tool: `calc/dials.py`, which uses the exact remainders of `calc/stackcalc.py`
and `calc/remainder.py`. Row = block 2, n stores, and a last store.
Status: tested by our arithmetic, for the row lengths and moduli listed.

| family | rows tried | moduli tried | result |
|---|---|---|---|
| round +3, stores of 2, last store 4 or 3 | 1 to 12 stores | 2, 4, 8, 16, 3, 9, 5, 7 | every leftover is the same from 2 stores on |
| round +4, stores of 3, last store 1, 2 or 3 | 1 to 9 stores | 3, 4, 12, 9, 5, 7 | every leftover is the same from 4 stores on |

In the second family the end of the row is 3, 7 or 11 (mod 12) for a last store
of 1, 2 or 3. Those are exactly the three end classes in the 923 saved maps.

**The law this shows (for these two families):** the block at the end of a long
row leaves the same remainder however long the row is. The length of the row
carries no news. Only the last store changes the end. So one row can tell the
next row only which ending the cut took.

    rounds  <=  (number of endings of the cut) - 1

Stores of 2: two endings, one is the halt, nothing is carried over. Every row is
treated alike. That is the conclusion of 20 Nov night, now with its reason.
Stores of 3: three endings, 2 rounds. Each further round costs one more ending,
so one more state. At that price 30 rounds would need some 30 states.

**Correction to the second step and to what I told Vishnu.** I said a round
that is not a multiple of 4 would free a second dial and raise the ceiling to
11. That was wrong. The mod 4 leftover is not frozen by the round. It is
settled like every other leftover, and would be settled at some other value
with another round. The number of classes is the number of endings, not the
product of moduli.

**What it says about the champions (thought, not tested).** They cannot be
working this way, or they would need a state per round. After our cut, the new
row is uniform: every store the same size, plus one last store. The cut wipes
out everything except its ending. The December champion's rebuilt list is not
uniform (its first list reads 5 4 4 4 4 4 2, and later ones differ). There the
news from one round to the next is a small list, not one ending.
So the line to follow is not "more dials". It is: **a rebuild that does not
make a uniform row.**

## The class map, fourth step (20 Dec 2026): a tail that piles up. Tested; it does not help.

The one change tested, in arithmetic only: at the end of a row the old last
stores stay, and the new last store is put in front of them.
Tools: `calc/tailpile.py` (follows the chain) and `calc/tailtable.py` (the
leftover for every tail). Both use `calc/stackcalc.py` and `calc/remainder.py`.
A tower-long row is stood in for by rows of 4 and 5 stores; the leftover is used
only when the two agree. Status: tested by our arithmetic, for the families listed.

| family | longest chain that halts, plain tail | same, piled tail |
|---|---|---|
| round +4, stores of 3 | 2 long rows | 2 long rows |
| round +7, stores of 3 | 2 | 2 |
| round +2, stores of 3 | 1 | 1 |
| stores of 2, rounds +1 to +7 | 1 | 1 |
| round +5, stores of 3 | no answer: rows of 4 and 5 stores do not agree yet | |

Where piling changes anything, it makes things worse: with round +4, first last
store 1 and halting leftover 0, the plain chain is 1, 2, 0 (halt), and the piled
chain is 1, 2, 1, 2, ... for 12 rounds with no halt.

**The reason, read off the table for round +4, stores of 3** (all 31 tails of
up to 4 entries):

    leftover at the end of a long row  =  1 + (sum of the last stores)   mod 3

The end of the row does read the whole tail, but only through its sum mod 3.
So however the tail is shaped, there are still three classes, and the ceiling
stays at 2 rounds. With simple piling the sum goes 1, 0, 1, 0, ... and never
reaches the halting value. This line is closed, and for a reason.

**What it says about the design (thought).** At the end of a row this engine
asks one question, the cut, and that question has m answers. Everything else
about the row is invisible to it. A long chain needs the end of a round to ask
several questions whose answers do not reduce to one number mod m.

**A fault found in our own tool on the way.** `python3 calc/stackcalc.py --test`
did not finish in 9 minutes here. In the part that ran (round +1 only) it
printed 35 wrong remainders, all for three cases: round +1, stores of 4 or 5,
first block 5 or 6, stores `[2,2,2,2]`. There the true end block is small (15)
and the formula gives 16: the formula does not cover a block too small to pay.
The self-test did not reach rounds +2 to +7 in that time, so I cannot say it
passes there. The families used above (rounds +3, +4, +7) start with blocks big
enough to pay, and the +4 results agree with the 923 saved maps; still, every
"tested by our arithmetic" in this note leans on this tool.
