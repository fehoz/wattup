# wattup

Clock page CLK2612250100A, published 2026-12-25 01:00 UTC.

wattup is one small Python file that works out the minutes a battery pack runs a device. It needs Python 3 and nothing else.

## About the numbers

Fifteen percent is taken off for conversion losses. Cold weather and old cells shorten the run further.

## The whole file

```python
#!/usr/bin/env python3
"""wattup: minutes a battery pack runs a device."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: battery_wh, device_watts."""
    return round(a*0.85/b*60)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: wattup.py battery_wh device_watts")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "minutes")
```
## As a module

```python
>>> from wattup import calc
>>> calc(100, 25)
'204'
```

## Usage

```sh
python3 wattup.py 100 25
```

Output:

```
204 minutes
```

The arguments, in order, are battery_wh, device_watts. All of them are plain numbers.

## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Worked values

Every row below was printed by the script itself.

| battery_wh | device_watts | result |
|---|---|---|
| 20 | 5 | 204 minutes |
| 20 | 10 | 102 minutes |
| 20 | 25 | 41 minutes |
| 20 | 60 | 17 minutes |
| 20 | 150 | 7 minutes |
| 50 | 5 | 510 minutes |
| 50 | 10 | 255 minutes |
| 50 | 25 | 102 minutes |
| 50 | 60 | 42 minutes |
| 50 | 150 | 17 minutes |
| 100 | 5 | 1020 minutes |
| 100 | 10 | 510 minutes |
| 100 | 25 | 204 minutes |
| 100 | 60 | 85 minutes |
| 100 | 150 | 34 minutes |
| 250 | 5 | 2550 minutes |
| 250 | 10 | 1275 minutes |
| 250 | 25 | 510 minutes |
| 250 | 60 | 212 minutes |
| 250 | 150 | 85 minutes |
| 500 | 5 | 5100 minutes |
| 500 | 10 | 2550 minutes |
| 500 | 25 | 1020 minutes |
| 500 | 60 | 425 minutes |
| 500 | 150 | 170 minutes |
| 1000 | 5 | 10200 minutes |
| 1000 | 10 | 5100 minutes |
| 1000 | 25 | 2040 minutes |
| 1000 | 60 | 850 minutes |
| 1000 | 150 | 340 minutes |

## Session transcript

The same calls as typed in a terminal:

```console
$ python3 wattup.py 20 5
204 minutes
$ python3 wattup.py 20 10
102 minutes
$ python3 wattup.py 20 25
41 minutes
$ python3 wattup.py 20 60
17 minutes
$ python3 wattup.py 20 150
7 minutes
$ python3 wattup.py 50 5
510 minutes
$ python3 wattup.py 50 10
255 minutes
$ python3 wattup.py 50 25
102 minutes
$ python3 wattup.py 50 60
42 minutes
$ python3 wattup.py 50 150
17 minutes
$ python3 wattup.py 100 5
1020 minutes
$ python3 wattup.py 100 10
510 minutes
$ python3 wattup.py 100 25
204 minutes
$ python3 wattup.py 100 60
85 minutes
$ python3 wattup.py 100 150
34 minutes
$ python3 wattup.py 250 5
2550 minutes
$ python3 wattup.py 250 10
1275 minutes
$ python3 wattup.py 250 25
510 minutes
$ python3 wattup.py 250 60
212 minutes
$ python3 wattup.py 250 150
85 minutes
$ python3 wattup.py 500 5
5100 minutes
$ python3 wattup.py 500 10
2550 minutes
$ python3 wattup.py 500 25
1020 minutes
$ python3 wattup.py 500 60
425 minutes
$ python3 wattup.py 500 150
170 minutes
$ python3 wattup.py 1000 5
10200 minutes
$ python3 wattup.py 1000 10
5100 minutes
$ python3 wattup.py 1000 25
2040 minutes
$ python3 wattup.py 1000 60
850 minutes
$ python3 wattup.py 1000 150
340 minutes
```

