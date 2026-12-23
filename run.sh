#!/bin/bash
# usage: ./run.sh story1 story2 ...   renders two at a time into out/ (about 11 minutes a pair)
cd "$(dirname "$0")"; printf "%s\n" "$@" | xargs -P2 -I{} sh -c 'python3 kit/make.py stories/{}.py render out/{}.mp4 >> work/{}.log 2>&1 || echo "FAILED {}" >> work/fail.log'
