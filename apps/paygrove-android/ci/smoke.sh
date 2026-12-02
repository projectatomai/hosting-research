#!/usr/bin/env bash
# Runs inside the emulator job: install, create a wallet, sync with signet, open Get paid. Screenshots to shots/.
set -x
mkdir -p shots
adb install -r Paygrove-test.apk
adb shell am start -n ai.paygrove.wallet/.MainActivity
sleep 12
tapText() {
  for i in 1 2 3 4 5 6; do
    adb shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1; adb pull /sdcard/ui.xml ui.xml >/dev/null 2>&1
    b=$(python3 - "$1" <<'PY'
import re,sys
s=open('ui.xml').read(); t=sys.argv[1]
for m in re.finditer(r'<node[^>]*>', s):
    n=m.group(0)
    if f'text="{t}"' in n or f'content-desc="{t}"' in n:
        x1,y1,x2,y2=map(int,re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',n).groups()); print((x1+x2)//2,(y1+y2)//2); break
PY
)
    if [ -n "$b" ]; then adb shell input tap $b; return 0; fi
    sleep 3
  done
  echo "not found: $1"; return 1
}
hasText() { adb shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1; adb pull /sdcard/ui.xml ui.xml >/dev/null 2>&1; grep -q "text=\"$1\"" ui.xml; }
adb exec-out screencap -p > shots/1-welcome.png
tapText "Create my wallet"; sleep 10
# The emulator has no Google account, so the passkey sheet can't finish; close it and the wallet opens without backup.
adb exec-out screencap -p > shots/2-passkey.png
for i in 1 2 3; do hasText "Get paid" && break; adb shell input keyevent 4; sleep 5; done
sleep 30
adb exec-out screencap -p > shots/3-home.png
tapText "Get paid"; sleep 3
tapText "Amount in dollars (optional)"; adb shell input text "12.50"; sleep 1
adb shell input keyevent 4; sleep 1
tapText "Ready to tap"; sleep 8
adb exec-out screencap -p > shots/4-ready-to-tap.png
adb shell input keyevent 4; sleep 2
adb logcat -d | grep -iE "paygrove|AndroidRuntime|bdk" | tail -80 > shots/logcat.txt
true
