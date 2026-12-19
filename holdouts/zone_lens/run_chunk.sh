#!/bin/bash
# run_chunk.sh K : stage 1 on lines K*3.2M+1 .. (K+1)*3.2M of the June list, two halves side by side.
F=/home/claude/data_june/june.txt
N=1600000
for h in 0 1; do
  a=$(( $1 * 2 * N + h * N + 1 )); b=$(( a + N - 1 ))
  ( sed -n "${a},${b}p;${b}q" $F | ./stage1 64000 $a > s1_$a.tsv 2> s1_$a.log ) &
done
wait
cat s1_*.log | sort -t' ' -k10 -n | tail -2
