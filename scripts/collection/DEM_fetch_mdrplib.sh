#!/bin/bash
# DEM track: download the 10 base MDRP (Grubhub) instances (o100t100s1p100) order/parameter files.
set -e
OUT="$1"
for i in 0 1 2 3 4 5 6 7 8 9; do
  d="${i}o100t100s1p100"; mkdir -p "$OUT/$d"
  for f in orders.txt instance_parameters.txt couriers.txt restaurants.txt; do
    curl -sL -o "$OUT/$d/$f" "https://raw.githubusercontent.com/grubhub/mdrplib/master/public_instances/$d/$f"
  done
done
