#!/usr/bin/env python3
"""Find full Linux filesystems and inode exhaustion in df output"""
import sys
threshold = int(sys.argv[1]) if len(sys.argv)>1 else 90
if not 0 <= threshold <= 100:
    sys.exit('Specify a percentage from 0 to 100')
rows = []
for line in sys.stdin:
    fields = line.split(None, 5)
    if len(fields)==6 and fields[4].endswith('%') and fields[4][:-1].isdigit():
        pct = int(fields[4][:-1])
        if pct >= threshold:
            rows.append((pct, fields[5].strip()))
for pct, mount in sorted(rows, reverse=True):
    print(f'{pct}% {mount}')
