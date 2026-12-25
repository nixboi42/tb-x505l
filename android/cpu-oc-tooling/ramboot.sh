# ramboot.sh IMG : adb -> bootloader -> boot from memory -> wait for Android + root
# Override with ADB=... PYTHON=... (python needs: pip install pyusb libusb-package)
I=$(realpath "$1") || exit 1; cd "$(dirname "$0")" || exit 1; export MSYS_NO_PATHCONV=1
A=${ADB:-adb}; P=${PYTHON:-python3}; T=../fastboot-rescue-tools
"$A" reboot bootloader 2>/dev/null; for i in $(seq 1 20); do sleep 2; timeout 10 "$P" $T/fb.py getvar product 2>&1 | grep -qiE 'okay|qc|msm|product|sdm' && break; done
timeout 60 "$P" $T/fbflash.py boot "$I" || exit 1
s=$(date +%s); for i in $(seq 1 60); do [ "$(timeout 5 "$A" shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = 1 ] && break; sleep 2; done
echo "boot_completed after $(( $(date +%s)-s ))s"; "$A" root; sleep 3; "$A" push test.sh /data/local/tmp/test.sh; "$A" shell uname -r
