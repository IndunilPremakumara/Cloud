#!/usr/bin/env python3
import sys

current = None
count = 0

for line in sys.stdin:
    try:
        line = line.strip()
        if "\t" not in line:
            continue
        key, value = line.split("\t")
        value = int(value)
        if key == current:
            count += value
        else:
            if current:
                print(f"{current}\t{count}")
            current = key
            count = value
    except:
        continue

if current:
    print(f"{current}\t{count}")