[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/imnotripper/csv-dedupe-sprint/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/imnotripper/csv-dedupe-sprint/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

# Fastest CSV Dedupe Sprint in Node

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).

`main.py` writes a compact Node program (669 chars) to `entry.txt`.
The program dedupes every `/input/*.in` file into `/output/*.out`:
header kept once, first occurrence of each whole line kept, order
preserved, one trailing empty line ignored, newline-terminated.

Design choices:
- Whole lines compared, fields never parsed — quoted commas safe.
- `Set.add` doubles as lookup: size grows only on first sight.
- Header seeded into output, not the seen-set.
- Single pass, no dependencies, Node standard library only.

Verified locally: edge cases pass; 1M rows dedupe in about a second.
