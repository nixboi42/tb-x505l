set -e
cd "$HOME/.local/share/tablet-native"
check_layout() {
    root_uuid=<UUID>
    boot_uuid=<UUID>
    PMOS_ROOT= PMOS_BOOT= SUBPARTITION_LOOP= SUBPARTITION_DEV= detached=
    losetup() {
        if [ "$1" = -d ]; then detached=yes; return; fi
        [ "$mode" != absent ] || return 1
        echo /dev/loop8
    }
    blkid() {
        case "$mode:$5" in
            badroot:*p2|badboot:*p1) echo wrong ;;
            *p2) echo "$root_uuid" ;;
            *p1) echo "$boot_uuid" ;;
        esac
    }
    eval "$(sed -n '/# TB-X505X: try/,/^    fi$/p' boot-functions.sh)"
    return 2
}
for mode in good badroot badboot absent; do
    if check_layout; then
        test "$mode" = good
        test "$PMOS_ROOT:$PMOS_BOOT" = /dev/loop8p2:/dev/loop8p1
    else
        test "$mode" != good
        test -z "$PMOS_ROOT$PMOS_BOOT$SUBPARTITION_LOOP"
        test "$mode" = absent || test "$detached" = yes
    fi
    echo "$mode OK"
done
