#!/bin/bash
# usage: ./publish.sh 2026-12-24 story1 story2 ...   puts out/*.mp4 on the "videos" branch (replacing the previous day's) and prints the public links in order
set -e
cd "$(dirname "$0")"; D=$1; shift; W=$(mktemp -d); O=$(git remote get-url origin)
R=$(echo "$O" | sed -E 's#^.*github.com[:/]##; s#\.git$##'); git -C "$W" init -q; git -C "$W" checkout -q --orphan videos
git -C "$W" config user.name "ItsVoidz Shorts"; git -C "$W" config user.email "ammaarhasan462-hub@users.noreply.github.com"; git -C "$W" remote add origin "$O"; mkdir "$W/$D"; i=0; F=-f
for s in "$@"; do i=$((i+1)); n=$(printf %02d $i)-$s.mp4; cp out/$s.mp4 "$W/$D/$n"; git -C "$W" add "$D/$n"; git -C "$W" commit -qm "Add $D $s"
 git -C "$W" push -q $F origin HEAD:refs/heads/videos 2>/dev/null || { sleep 6; git -C "$W" push -q $F origin HEAD:refs/heads/videos; }; F=; done
i=0; for s in "$@"; do i=$((i+1)); u=https://raw.githubusercontent.com/$R/videos/$D/$(printf %02d $i)-$s.mp4; echo "$(curl -sIL -o /dev/null -w '%{http_code}' "$u") $u"; done; rm -rf "$W"
