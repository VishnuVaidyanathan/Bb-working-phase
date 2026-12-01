#!/bin/bash
# Quick_Sim (Shawn Ligocki's tool, called from scratch) on the kept group-C tables with 10-19 blocks.
# Two halves side by side; each result is saved as it comes; a stopped run goes on where it was.
S=/tmp/claude-0/-home-claude/4b1f9c95-7cd8-5462-90c3-009c8e8939ee/scratchpad
O="$(cd "$(dirname "$0")" && pwd)/c15"
half(){ p=$1; touch $O/qs10.$p.txt; grep -vxFf <(cut -d' ' -f1 $O/qs10.$p.txt) $S/k/c10.part.$p > $S/k/todo.$p; $S/rescreen/lv2.sh $S/k/todo.$p 4 >> $O/qs10.$p.txt; }
export -f half; export S O
printf '%s\n' aa ab | xargs -P 2 -I{} bash -c 'half {}'
