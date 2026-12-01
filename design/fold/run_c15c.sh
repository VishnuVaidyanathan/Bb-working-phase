#!/bin/bash
# Piece "c" of group C was too big for one 2-hour run, so it is split again by the 17th digit.
S=/tmp/claude-0/-home-claude/4b1f9c95-7cd8-5462-90c3-009c8e8939ee/scratchpad
cd "$(dirname "$0")/c15"
one(){ d=$1; [ -f c$d.done ] && return; $S/eight/grow "0 2 5 6 2 4 9 5 6 2 4 9 4 8 a c $d" 400 print 2>c$d.grow | $S/k/fold3 60000 0.7 > c$d.keep.tmp 2>c$d.sum && mv c$d.keep.tmp c$d.keep && touch c$d.done; }
export -f one; export S
printf '%s\n' 0 1 2 3 4 5 6 7 8 9 a b c d | xargs -P 2 -I{} bash -c 'one {}'
cat c?.sum
