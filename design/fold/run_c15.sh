#!/bin/bash
# Group C: every table whose run starts with the first 15 digits of Pavel Kropitz's Nov 2026 champion,
# split by the 16th digit so that a stopped run can go on.  Keeps tables whose drags really jump (fold3).
S=/tmp/claude-0/-home-claude/4b1f9c95-7cd8-5462-90c3-009c8e8939ee/scratchpad
cd "$(dirname "$0")/c15"
one(){ d=$1; [ -f $d.done ] && return; $S/eight/grow "0 2 5 6 2 4 9 5 6 2 4 9 4 8 a $d" 400 print 2>$d.grow | $S/k/fold3 60000 0.7 > $d.keep.tmp 2>$d.sum && mv $d.keep.tmp $d.keep && touch $d.done; }
export -f one; export S
printf '%s\n' 0 1 2 3 4 5 6 7 8 9 a b c d | xargs -P 2 -I{} bash -c 'one {}'
cat *.sum
