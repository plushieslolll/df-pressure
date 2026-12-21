#!/usr/bin/env python3
"""Find full Linux filesystems and inode exhaustion in df output"""
import json
import sys
import re

jsonl = sys.argv[1:2] == ['--jsonl']
if jsonl:
    del sys.argv[1]

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 df-pressure.py [--jsonl] [MIN_PERCENT]")
    print(__doc__)
    print('Use --jsonl first for one JSON object per result.')
    print('Pipe df -P for blocks or df -Pi for inodes. Pass a minimum percent. Rows without numeric percentages are skipped. Default threshold: 90%.')
    print('Example: python3 df-pressure.py 90 < example.txt')
    sys.exit(0)

if len(sys.argv) > 2:
    sys.exit('Expected one threshold')
text = sys.argv[1] if len(sys.argv) > 1 else '90'
if not re.fullmatch(r'[0-9]{1,3}%?', text):
    sys.exit('Expected a percentage such as 90 or 90%')
threshold = int(text.removesuffix('%'))
if not 0 <= threshold <= 100:
    sys.exit('Specify a percentage from 0 to 100')
rows = []
for line in sys.stdin:
    match = re.match(r'^.+?\s+\d+\s+-?\d+\s+-?\d+\s+(\d+)%\s+(.+)$', line)
    if match and int(match[1]) >= threshold:
        rows.append((int(match[1]), match[2]))
for pct, mount in sorted(rows, reverse=True):
    if jsonl:
        print(json.dumps({
            'mount': mount,
            'used_percent': pct,
        }, allow_nan=False))
    else:
        print(f'{pct}% {mount}')
