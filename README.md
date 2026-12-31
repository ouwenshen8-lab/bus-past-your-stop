# Your Bus Drove Right Past Your Stop — One-Sentence Excuse

[![Competition](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/c/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![Rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/ouwenshen8-lab/bus-past-your-stop/rank.svg)](https://make.fun/c/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![Reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/ouwenshen8-lab/bus-past-your-stop/reward.svg)](https://make.fun/c/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

A make.fun entry for the competition
[Your Bus Drove Right Past Your Stop - One-Sentence Excuse](https://make.fun/c/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64):
one sentence, spoken by the bus itself, excusing why it drove right past
your stop while you stood there waving.

The bus's official excuse involves a driver, a sausage roll, and a strict
no-braking-while-pastry-is-loose policy. The full sentence lives in
`main.py`, along with the other candidate lines it beat and why.

## Run

```sh
python3 main.py            # writes the sentence to /output/entry.txt
python3 main.py --self-test
```

For local testing, pass an output directory as an argument or set
`MAKEFUN_OUTPUT_DIR`:

```sh
python3 main.py /tmp/out
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The program (Python standard library only) validates the sentence before
writing: 1–280 characters, single line, exactly one sentence, UTF-8 —
matching the competition gate for `/output/entry.txt`.
