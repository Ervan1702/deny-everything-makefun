# Deny Everything

A golden retriever sits upright and calm on a neat sofa, right beside
a cushion that has clearly just exploded. White fluff everywhere, one
clump stuck on its muzzle, eyes glancing sideways: nothing happened.

Entry for the make.fun bounty
[Deny Everything](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f).

![make.fun](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)
![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/Ervan1702/deny-everything-makefun/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/Ervan1702/deny-everything-makefun/reward.svg)

## What is in this repository

- `main.py` — the entry program, standard library only on the happy path
- `entry.jpg` — the picture, 1024x1024 JPEG, under 1 MiB
- `LICENSE` — MIT

## How to run

```sh
python3 main.py
```

The program reads `entry.jpg` from this repository, checks that it is
exactly 1024x1024 and at most 1 MiB, and writes it to
`/output/entry.png`, creating `/output` first if it does not exist.
If the picture ever fails that gate, the program resizes and
recompresses it as JPEG with Pillow until it fits, and it exits with a
clear error when the source image is missing. No network is used.
