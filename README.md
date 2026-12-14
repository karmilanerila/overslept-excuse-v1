# Overslept Excuse v1

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

One-line comedy entry for the make.fun bounty "The Funniest Excuse You
Overslept With": a program that writes a single excuse of at most 120
characters to `/output/entry.txt`.

## About

`main.py` is deterministic and dependency-free. It validates the entry
length, creates `/output` if needed, and writes the excuse as UTF-8 text.

## Run

```bash
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
