#!/bin/bash
# slices of a holiday side by side: potong.sh ikut map,x,y=a-b ...
K=$1; shift; mkdir -p out; for a in "$@"; do DI=${a%%=*} LIBUR=${a##*=} AWAL=1 timeout 66 node terbang.js ${MODE:-desk} sabang Mobil 0 $K > out/v${a##*=}.txt 2>&1 & done; wait
for a in "$@"; do echo "== $a"; cut -c1-${L:-400} out/v${a##*=}.txt | grep -v '^ *at \|^$'; done
