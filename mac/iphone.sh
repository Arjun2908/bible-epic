#!/bin/bash
# Builds the iPhone app on this Mac. It signs in with the Apple account that is in Xcode; no key or password is asked for, stored or sent.
#   curl -fsSL https://raw.githubusercontent.com/Arjun2908/bible-epic/main/mac/iphone.sh | bash              builds and sends it to TestFlight
#   curl -fsSL https://raw.githubusercontent.com/Arjun2908/bible-epic/main/mac/iphone.sh | bash -s test      runs the app's tests in a simulator (about half an hour, with sound)
# Everything it makes is in ~/emmaus-studio/iphone.
set -uo pipefail
main() {
WHAT=${1:-testflight}; D="$HOME/emmaus-studio/iphone"; mkdir -p "$D/bin"; cd "$D" || exit 1; R=https://github.com/Arjun2908/bible-epic
stop() { echo; echo "$1"; exit 1; }
SDK=$(xcrun --sdk iphoneos --show-sdk-version 2> /dev/null)
case "$SDK" in 2[6-9]*|[3-9][0-9]*) ;; *) stop "Xcode 26 or newer is needed (found: iOS SDK ${SDK:-none}). Install or update Xcode from the App Store, open it once, and run this again. If it is installed: sudo xcode-select -s /Applications/Xcode.app";; esac
echo "Xcode with the iOS $SDK SDK"
if [ -d src/.git ]; then git -C src fetch -q --depth 1 origin main && git -C src reset -q --hard FETCH_HEAD || stop "The newest version could not be fetched."
else git clone -q --depth 1 --filter=blob:none --sparse "$R" src && git -C src sparse-checkout set app || stop "The app could not be fetched."; fi
echo "Version of the app: $(git -C src log -1 --format='%h, %cd' --date=format:'%d %b %H:%M')"
if ! command -v xcodegen > /dev/null; then
  [ -x bin/xcodegen/bin/xcodegen ] || { curl -fsSL https://github.com/yonaskolb/XcodeGen/releases/latest/download/xcodegen.zip -o x.zip && unzip -qo x.zip -d bin && rm x.zip || stop "XcodeGen could not be fetched. Try: brew install xcodegen"; }
  export PATH="$D/bin/xcodegen/bin:$PATH"
fi

if [ "$WHAT" = test ]; then
  rm -rf out shots; mkdir shots
  caffeinate -i src/app/ios/check/run.sh https://arjun2908.github.io/bible-epic out < /dev/null 2>&1 | tee test.txt | grep -E "^(===|PASSED|FAILED|simulator|built)|error:"
  for f in out/*.png; do [ -f "$f" ] && sips -s format jpeg -s formatOptions 80 -Z 1100 "$f" --out "shots/$(basename "$f" .png).jpg" > /dev/null; done
  sed -e "s|$HOME|~|g" -e "s|$USER|me|g" test.txt | cut -c1-600 > shots/test.txt
  cd shots && git init -q -b x && git add . && git -c user.name=emmaus-studio -c user.email=bot@users.noreply.github.com commit -qm "iPhone screens from the Mac"
  if GIT_TERMINAL_PROMPT=0 git push -qf "$R" x:refs/heads/studio/screens 2> /dev/null; then echo "Done. Claude can see the screens now."; else echo "Done. The screens are in ~/emmaus-studio/iphone/shots."; fi
  exit 0
fi

# which developer team: the one that made the app in App Store Connect
if [ ! -s team ]; then
  T=$({ security find-certificate -a -c "Apple D" -p 2> /dev/null | awk '/BEGIN/{c=""}{c=c $0 "\n"}/END/{printf "%s", c | "openssl x509 -noout -subject -nameopt sep_multiline,utf8"; close("openssl x509 -noout -subject -nameopt sep_multiline,utf8")}' | awk -F= '/ OU=/{u=$2}/ O=/{print u "  " $2}'
    defaults read com.apple.dt.Xcode 2> /dev/null | awk -F' = ' '/teamID = /{gsub(/[";]/,"",$2);i=$2}/teamName = /{gsub(/[";]/,"",$2);if(i)print i "  " $2;i=""}'; } | grep -E '^[A-Z0-9]{10}  ' | sort -u -k1,1)
  if [ -n "$T" ]; then echo; echo "Developer teams on this Mac:"; echo "$T"; else echo; echo "No team was found on this Mac. The ID is on developer.apple.com/account under Membership. Also sign in once in Xcode > Settings > Accounts."; fi
  echo; echo "Which one made the app (your own, not a company's)? Paste its 10-character Team ID:"
  read -r I < /dev/tty; I=$(echo "$I" | tr -cd 'A-Z0-9'); [ ${#I} = 10 ] || stop "That is not a Team ID."; echo "$I" > team
fi
TEAM=$(cat team); N=$(date -u +%y.%-m%d).$((10#$(date -u +%H) * 60 + 10#$(date -u +%M)))
cd src/app/ios || exit 1; xcodegen --quiet || stop "The Xcode project could not be made."
echo "Building $N, a few minutes..."; rm -rf "$D/Emmaus.xcarchive" "$D/send"
xcodebuild archive -project Emmaus.xcodeproj -scheme Emmaus -configuration Release -destination 'generic/platform=iOS' -derivedDataPath "$D/dd" -archivePath "$D/Emmaus.xcarchive" CODE_SIGNING_ALLOWED=NO CURRENT_PROJECT_VERSION="$N" > "$D/build.txt" 2>&1 < /dev/null \
  || { grep -E "error:" "$D/build.txt" | sort -u | head -20; stop "It did not build. Please paste the lines above to Claude."; }
P="$D/export.plist"; plutil -create xml1 "$P"; for s in method=app-store-connect destination=upload signingStyle=automatic "teamID=$TEAM"; do plutil -insert "${s%%=*}" -string "${s#*=}" "$P"; done
plutil -insert uploadSymbols -bool true "$P"; plutil -insert manageAppVersionAndBuildNumber -bool false "$P"
echo "Sending it to TestFlight... (if the Mac asks for your login password, that is Xcode signing the app)"
if xcodebuild -exportArchive -archivePath "$D/Emmaus.xcarchive" -exportOptionsPlist "$P" -exportPath "$D/send" -allowProvisioningUpdates > "$D/send.txt" 2>&1 < /dev/null; then
  echo; echo "Sent. Build $N appears in TestFlight in about 5 to 15 minutes."
else
  grep -E "error:|Error" "$D/send.txt" | sort -u | cut -c1-400 | head
  echo "(Wrong team? rm ~/emmaus-studio/iphone/team and start again. No accounts? Xcode > Settings > Accounts.)"; stop "It was built but not sent. Please paste the lines above to Claude."
fi
}
main "$@"
