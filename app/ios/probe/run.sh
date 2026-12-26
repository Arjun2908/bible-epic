#!/bin/bash
# Build the app, start a simulator and run every probe. usage: run.sh FIXTURE FILM.mp4 OUT   (IOS_MAJOR=18 for an older iOS)
set -uo pipefail
IOS=$(cd "$(dirname "$0")/.." && pwd); FIX=$(cd "$1" && pwd); FILM=$2; mkdir -p "$3"; OUT=$(cd "$3" && pwd)
{ sw_vers; xcodebuild -version; sysctl -n hw.memsize hw.ncpu; } | tee "$OUT/machine.txt"
"$IOS/../tests/stage.sh" "$FIX" /tmp/site
# the newest plain iPhone of the newest iOS on this machine, or of IOS_MAJOR
read -r UDID NAME < <(xcrun simctl list devices available -j | python3 -c "
import json,sys,re
D=json.load(sys.stdin)['devices']; c=[(tuple(map(int,re.findall(r'iOS-(\d+)-(\d+)',k)[0])),d['name'],d['udid'],k) for k in D if 'iOS-' in k for d in D[k] if re.fullmatch(r'iPhone \d+',d['name']) and re.search(r'iOS-${IOS_MAJOR:-\d+}-',k)]
v=max(c); print(v[2],v[1],v[3].split('.')[-1])")
echo "simulator: $NAME" | tee -a "$OUT/machine.txt"; xcrun simctl boot "$UDID"; xcrun simctl bootstatus "$UDID" -b > /dev/null
python3 "$IOS/probe/server.py" /tmp/site "$FILM" "$OUT" "$UDID" 2> "$OUT/server-errors.txt" & SERVER=$!
cd "$IOS" && xcodegen --quiet || exit 1
X=(-project Emmaus.xcodeproj -scheme Emmaus -destination "id=$UDID" -derivedDataPath /tmp/dd -parallel-testing-enabled NO)
xcodebuild build-for-testing "${X[@]}" -quiet 2>&1 | tail -40; [ "${PIPESTATUS[0]}" = 0 ] || exit 1
BAD=0
for t in ${TESTS:-testLocked testCanvasInApp testCanvasLimits testSafariTurn testCanvasInSafari testNativeFilms testSafariFilms}; do
  xcodebuild test-without-building "${X[@]}" -only-testing "Probes/Probes/$t" > "$OUT/$t.txt" 2>&1 && echo "ok  $t" || { echo "BAD $t"; grep -E 'error:|failed' "$OUT/$t.txt" | head -5; BAD=1; }
done | tee "$OUT/tests.txt"
xcrun simctl spawn "$UDID" log show --last 40m --style compact --predicate 'process CONTAINS "WebContent" AND (eventMessage CONTAINS[c] "canvas" OR eventMessage CONTAINS[c] "jetsam" OR eventMessage CONTAINS[c] "memory")' 2>/dev/null | head -200 > "$OUT/webcontent-log.txt"
find ~/Library/Logs/DiagnosticReports -name '*.ips' -newer "$OUT/machine.txt" -exec cp {} "$OUT/" \; 2>/dev/null
kill $SERVER; python3 "$IOS/probe/report.py" "$OUT" | tee "$OUT/report.txt"; swift "$IOS/probe/read.swift" "$OUT"/*.png | tee "$OUT/screens.txt"; ls "$OUT"/*.mov > /dev/null 2>&1 && swift "$IOS/probe/black.swift" "$OUT"/*.mov 2> /dev/null
head -c 6000 "$OUT/webcontent-log.txt"; ! grep -q BAD "$OUT/tests.txt"
