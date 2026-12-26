# nipchill

Clock page CLK2612262330A, published 2026-12-26 23:30 UTC.

Still frost can feel kinder than a mild day with a gale blowing through it.

A pocket calculator for the wind chill temperature on a cold day, kept in a single file called `nipchill.py`.

## Table

Common cases, all generated with `nipchill`.

| temp_c | wind_kmh | nipchill says |
|---|---|---|
| -25 | 5 | -30.0 degrees C felt |
| -25 | 10 | -33.2 degrees C felt |
| -25 | 20 | -36.8 degrees C felt |
| -25 | 35 | -40.0 degrees C felt |
| -25 | 60 | -43.4 degrees C felt |
| -15 | 5 | -18.6 degrees C felt |
| -15 | 10 | -21.2 degrees C felt |
| -15 | 20 | -24.2 degrees C felt |
| -15 | 35 | -26.8 degrees C felt |
| -15 | 60 | -29.5 degrees C felt |
| -8 | 5 | -10.7 degrees C felt |
| -8 | 10 | -12.9 degrees C felt |
| -8 | 20 | -15.3 degrees C felt |
| -8 | 35 | -17.5 degrees C felt |
| -8 | 60 | -19.9 degrees C felt |
| -2 | 5 | -3.9 degrees C felt |
| -2 | 10 | -5.7 degrees C felt |
| -2 | 20 | -7.8 degrees C felt |
| -2 | 35 | -9.6 degrees C felt |
| -2 | 60 | -11.5 degrees C felt |
| 3 | 5 | 1.8 degrees C felt |
| 3 | 10 | 0.3 degrees C felt |
| 3 | 20 | -1.5 degrees C felt |
| 3 | 35 | -3.0 degrees C felt |
| 3 | 60 | -4.6 degrees C felt |
| 8 | 5 | 7.5 degrees C felt |
| 8 | 10 | 6.2 degrees C felt |
| 8 | 20 | 4.9 degrees C felt |
| 8 | 35 | 3.6 degrees C felt |
| 8 | 60 | 2.3 degrees C felt |

## Session transcript

Raw command line history for `nipchill`.

```console
$ python3 nipchill.py -25 5
-30.0 degrees C felt
$ python3 nipchill.py -25 10
-33.2 degrees C felt
$ python3 nipchill.py -25 20
-36.8 degrees C felt
$ python3 nipchill.py -25 35
-40.0 degrees C felt
$ python3 nipchill.py -25 60
-43.4 degrees C felt
$ python3 nipchill.py -15 5
-18.6 degrees C felt
$ python3 nipchill.py -15 10
-21.2 degrees C felt
$ python3 nipchill.py -15 20
-24.2 degrees C felt
$ python3 nipchill.py -15 35
-26.8 degrees C felt
$ python3 nipchill.py -15 60
-29.5 degrees C felt
$ python3 nipchill.py -8 5
-10.7 degrees C felt
$ python3 nipchill.py -8 10
-12.9 degrees C felt
$ python3 nipchill.py -8 20
-15.3 degrees C felt
$ python3 nipchill.py -8 35
-17.5 degrees C felt
$ python3 nipchill.py -8 60
-19.9 degrees C felt
$ python3 nipchill.py -2 5
-3.9 degrees C felt
$ python3 nipchill.py -2 10
-5.7 degrees C felt
$ python3 nipchill.py -2 20
-7.8 degrees C felt
$ python3 nipchill.py -2 35
-9.6 degrees C felt
$ python3 nipchill.py -2 60
-11.5 degrees C felt
$ python3 nipchill.py 3 5
1.8 degrees C felt
$ python3 nipchill.py 3 10
0.3 degrees C felt
$ python3 nipchill.py 3 20
-1.5 degrees C felt
$ python3 nipchill.py 3 35
-3.0 degrees C felt
$ python3 nipchill.py 3 60
-4.6 degrees C felt
$ python3 nipchill.py 8 5
7.5 degrees C felt
$ python3 nipchill.py 8 10
6.2 degrees C felt
$ python3 nipchill.py 8 20
4.9 degrees C felt
$ python3 nipchill.py 8 35
3.6 degrees C felt
$ python3 nipchill.py 8 60
2.3 degrees C felt
```

## Run it

For example, `nipchill` can be called so:

```sh
python3 nipchill.py -2 5
```

What `nipchill` writes back:

```
-3.9 degrees C felt
```

Supply temp_c, wind_kmh as bare numbers, units left off.

## What it does not do

Run offline, run anywhere: `nipchill` keeps no state. Only the count of arguments is checked before conversion, so odd values give odd answers.

## The whole file

`nipchill.py` is short enough to show here:

```python
#!/usr/bin/env python3
"""nipchill: wind chill temperature on a cold day."""
import sys


def calc(temp_c, wind_kmh):
    """nipchill takes temp_c, wind_kmh."""
    return round(13.12+0.6215*temp_c-11.37*wind_kmh**0.16+0.3965*temp_c*wind_kmh**0.16, 1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: nipchill.py temp_c wind_kmh")
    nipchill_in = [float(x) for x in sys.argv[1:]]
    print(calc(*nipchill_in), "degrees C felt")
```
## Assumptions

This is the North American index, meant for air at ten degrees or colder and a noticeable breeze.

## From Python

The function behind `nipchill` can be called directly:

```python
>>> from nipchill import calc
>>> calc(-2.0, 5.0)
-3.9
```

