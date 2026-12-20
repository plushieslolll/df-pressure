#!/usr/bin/env python3
"""Find full Linux filesystems and inode exhaustion in df output"""
import sys
import re
threshold = int(sys.argv[1]) if len(sys.argv)>1 else 90
if not 0 <= threshold <= 100:
    sys.exit('Specify a percentage from 0 to 100')
rows = []
for line in sys.stdin:
    match = re.match(r'^.+?\s+\d+\s+-?\d+\s+-?\d+\s+(\d+)%\s+(.+)$', line)
    if match and int(match[1]) >= threshold:
        rows.append((int(match[1]), match[2]))
for pct, mount in sorted(rows, reverse=True):
    print(f'{pct}% {mount}')
