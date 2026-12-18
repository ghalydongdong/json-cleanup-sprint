# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/competitions/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/ghalydongdong/json-cleanup-sprint/rank.svg)](https://make.fun/competitions/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/ghalydongdong/json-cleanup-sprint/reward.svg)](https://make.fun/competitions/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the make.fun competition `u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88`.

`main.py` writes `/output/entry.txt`: the source of a Node.js 22 program
(standard library only) that reads a JSON array of objects from stdin,
keeps the first record for each `id` in one pass with a `Map`, sorts the
survivors by ascending numeric `id` (negatives and large safe integers
handled numerically), preserves every field, and writes exactly the
resulting JSON array to stdout. An empty array returns `[]`.
