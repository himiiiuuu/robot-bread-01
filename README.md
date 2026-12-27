# A Friendly Robot Trying to Bake

[![make.fun](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706.svg)](https://make.fun/c/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/himiiiuuu/robot-bread-01/rank.svg)](https://make.fun/c/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/himiiiuuu/robot-bread-01/reward.svg)](https://make.fun/c/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)

One image of a friendly robot doing its best to bake bread: earnest,
a little flour-dusted, and very proud of the loaf.

## How it works

`main.py` uses only the Python standard library. It copies the bundled
`bread.jpg` (1024×1024) to `entry.png` inside `$MAKEFUN_OUTPUT_DIR`,
falling back to `/output` when that variable is not set, verifies the
copied size matches the source, and exits with status 0.

Run it with:

```sh
python3 main.py
```
