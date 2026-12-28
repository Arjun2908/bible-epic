#!/bin/bash
# Build the app without signing, start a simulator, run the tests and print what was measured. usage: run.sh SITE OUT   (TESTS="testFilm ..." picks some)
set -uo pipefail
IOS=$(cd "$(dirname "$0")/.." && pwd); SITE=$1; mkdir -p "$2"; OUT=$(cd "$2" && pwd)
# the newest Xcode whose own iOS is installed as a simulator: Liquid Glass needs the iOS 26 SDK
RT=$(xcrun simctl list runtimes); for x in $(ls -d /Applications/Xcode_*.app | sort -rV); do v=$(DEVELOPER_DIR=$x/Contents/Developer xcrun --sdk iphonesimulator --show-sdk-version 2> /dev/null); case $v in 2[6-9]*) if echo "$RT" | grep -q "iOS $v "; then export DEVELOPER_DIR=$x/Contents/Developer; break; fi;; esac; done
sw_vers -productVersion; xcodebuild -version | sed -n 1p
read -r UDID NAME < <(xcrun simctl list devices available -j | python3 -c "
import json,sys,re
D=json.load(sys.stdin)['devices']; c=[(tuple(map(int,re.findall(r'iOS-(\d+)-(\d+)',k)[0])),d['name'],d['udid']) for k in D if 'iOS-' in k for d in D[k] if re.fullmatch(r'iPhone \d+',d['name'])]
v=max(c); print(v[2],v[1],'with iOS','.'.join(map(str,v[0])))")
echo "simulator: $NAME"; xcrun simctl boot "$UDID" 2> /dev/null &
cd "$IOS" && xcodegen --quiet || exit 1
X=(-project Emmaus.xcodeproj -scheme Emmaus -destination "id=$UDID" -derivedDataPath /tmp/dd -parallel-testing-enabled NO CODE_SIGN_IDENTITY=- CODE_SIGNING_REQUIRED=NO)
xcodebuild build-for-testing "${X[@]}" > "$OUT/build.txt" 2>&1 || { grep -E "error:" "$OUT/build.txt" | sort -u | head -60; exit 1; }
grep -E "warning:" "$OUT/build.txt" | grep "$IOS/Emmaus" | sed "s|$IOS/||" | sort -u | head -30; echo "built. App: $(du -sh /tmp/dd/Build/Products/Debug-iphonesimulator/Emmaus.app | cut -f1)"
swiftc -O "$IOS/check/find.swift" -o /tmp/find || echo "no find"
xcrun simctl bootstatus "$UDID" -b > /dev/null
python3 "$IOS/check/server.py" "$SITE" "$OUT" "$UDID" & SERVER=$!
BAD=0
for t in ${TESTS:-testWelcome testMoment testPaused testLocked testLook testDownloads testPageEnds}; do
  S=$(date '+%Y-%m-%d %H:%M:%S'); echo "=== $t"; xcodebuild test-without-building "${X[@]}" -only-testing "Tests/AppTests/$t" > "$OUT/$t.txt" 2>&1 && echo "PASSED $t" || { echo "FAILED $t"; grep -E 'error:' "$OUT/$t.txt" | sed 's/.*error: //' | head -8; BAD=1; }
  xcrun simctl spawn "$UDID" log show --start "$S" --style compact --predicate 'subsystem == "app.emmaus"' 2> /dev/null | grep app.emmaus: | sed -E 's/^[0-9-]+ ([0-9:.]+) .*\[app\.emmaus:app\] /\1 APP /' | tee -a "$OUT/app.txt"
  [ $t = testLocked ] && xcrun simctl spawn "$UDID" log show --start "$S" --info --style compact --predicate '(process == "mediaremoted" OR process == "SpringBoard") AND (eventMessage CONTAINS[c] "emmaus") AND (eventMessage CONTAINS "PlaybackState changed" OR eventMessage CONTAINS "setting supportedCommands" OR eventMessage CONTAINS[c] "sendcommand" OR eventMessage CONTAINS[c] "active player" OR eventMessage CONTAINS[c] "activeplayer" OR eventMessage CONTAINS[c] "elected")' 2> /dev/null | cut -c1-300 | head -40
done
kill $SERVER; find ~/Library/Logs/DiagnosticReports -name 'Emmaus*.ips' -exec sh -c 'cp "$1" "$2"; head -c 3000 "$1"' _ {} "$OUT" \; 2> /dev/null
swift "$IOS/check/read.swift" "$OUT"/*.png; ls "$OUT"/*.mov > /dev/null 2>&1 && swift "$IOS/check/black.swift" "$OUT"/*.mov 2> /dev/null
exit $BAD
