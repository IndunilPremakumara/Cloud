#!/usr/bin/env python3
import sys
import csv

for line in sys.stdin:
    try:
        line = line.strip()
        if not line:
            continue
        row = next(csv.reader([line]))
        protocol = row[1].strip().lower()
        attack_type = row[41].strip().lower()
        is_attack = "normal" if attack_type == "normal" else "attack"
        key = f"{protocol},{is_attack}"
        print(f"{key}\t1")
    except:
        continue