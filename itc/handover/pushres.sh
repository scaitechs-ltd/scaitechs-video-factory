#!/bin/bash
# usage: pushres.sh "message" dir...   : puts my versions of the changed files on top of the newest i18n-results
cd /home/claude/wt-res; git config gc.auto 0; M="$1"; shift; rm -rf /tmp/ov; mkdir /tmp/ov
{ git diff --name-only HEAD -- "$@"; git ls-files -o --exclude-standard -- "$@"; } | sort -u > /tmp/ov.txt; wc -l < /tmp/ov.txt; [ -s /tmp/ov.txt ] || exit 0
tar cf /tmp/ov.tar -T /tmp/ov.txt
for i in $(seq 25); do
 git fetch -q --depth=1 --filter=blob:none origin i18n-results; git checkout -q -f --detach FETCH_HEAD; tar xf /tmp/ov.tar; git add -- $(cat /tmp/ov.txt | cut -d/ -f1 | sort -u); git commit -qm "$M"; git push -q origin HEAD:i18n-results 2>/dev/null && echo pushed && exit 0; sleep 2
done; echo FAILED; exit 1
