# df-pressure

Find full Linux filesystems and inode exhaustion in df output.

Pipe `df -P` for blocks or `df -Pi` for inodes. Pass a minimum percent. Rows without numeric percentages are skipped.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 df-pressure.py 90 < example.txt
```

```text
91% /
```

Replace example.txt with your own input or pipe text to the script.

## JSON Lines

Write filesystem usage as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 df-pressure.py --jsonl 90 < example.txt
```

First output record

```json
{"mount": "/", "used_percent": 91}
```

## Test

Run `python3 test_cli.py` to check the command line examples.

## Input notes

A source like /dev/My Disk used to shift the capacity column and silently hide a full filesystem. The parser now locates the numeric block counts and percentage together, preserving spaces in the mount point.
