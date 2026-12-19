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
  could: one state was only a pass-through. We have loose designs that work:
  the 9-state tower of towers that halts (`design/squeeze/`) and the 8-state
  nested counters (`design/counter/`). Looking in them for a state that only
  passes through is cheap and has not been done.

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

1. Pass-through check on our own 8 and 9-state hand designs.
2. Read the dismissed piles by their law, starting with the uneven tripling row.
3. For any design by hand: write the round first, and ask what it leaves behind
   that a rarer corner could count.
