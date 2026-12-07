#!/bin/sh
# Prints "<connector> <i2c bus> <brightness> <max>" for each monitor that
# answers DDC/CI. Prints nothing without ddcutil or such monitors.
ddcutil detect --terse 2>/dev/null | awk '
  /^Display /                 { ok = 1 }
  /^Invalid /                 { ok = 0 }
  ok && /^ *I2C bus:/         { sub(/.*\/i2c-/, ""); bus = $0 }
  ok && /^ *DRM connector:/   { sub(/.*card[0-9]+-/, ""); print $0, bus }
' | while read -r conn bus; do
  # "VCP 10 C <current> <max>"
  set -- $(ddcutil --bus "$bus" getvcp 10 --terse 2>/dev/null)
  [ "$1" = VCP ] && echo "$conn $bus $4 $5"
done
