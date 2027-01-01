# Development, checks and release

## While you work

- Read the code the task touches, not every level. Every level folder has copies of the code they share: `engine.js`, `near.js`, `weather.js` and the controls in `game.js`. Change that code in [shared](../shared/README.md), never in a level, then run `node shared/sync.js --write`.
- Add a test for a bug that can be reproduced. Keep saves, keyboard, controller and touch working.
- Run only the check that answers your question, such as `node check/check.js level3 --quick`. Don't run the full set before pushing, and don't repeat a check when nothing changed.

## What GitHub runs

A pull request checks what it changed, side by side, and ends with one report. [check/ci.py](../check/ci.py) holds the rules, and `python check/ci.py plan --base origin/main` shows them for your change.

| Changed | Runs |
|---|---|
| Anything | Touch block, edge catching and the tests of these tools |
| One level's folder, rules or light | That level: full level check and browser test. The folder also brings in the packed game |
| `engine.js`, `near.js`, the level check, the browser test, `play/build.py`, the workflow, or a file it doesn't know | Every level and the packed game |
| `play/` | The packed game: build, menu with every cat, phones, offline play |
| Level 6, or a later level in plain shapes | That level, until the finished one replaces it |
| Finished art | The [art check](../check/art.py), again whenever the description is edited |
| Only documents | The quick checks |
| `main`, before publishing | Everything |

For art, a comment on the pull request shows before and after, one above the other, and every push replaces it. The pictures live on the branch `art-previews`, which is only for that and never merges.

A planned check without a result counts as failed.

**Read the report, not the logs.** `FAIL`: fix it, run that one check here until it passes, then push once. If it also fails on `main`, say so; it still isn't a pass. Don't rerun an unchanged failure without a reason to expect something else. `LOOK`: it works, but say in the pull request whether it is fine.

Left for you: look at the change in the game (`check/look.py` for art, or play it), and judge what a script can't. After changing `check.js`, also break a level on purpose and see that it is caught. Its own `--self-test` is out of date with Over the rooftops and crashes on `main`, so it isn't in the GitHub run.

To run things yourself: `pip install -r requirements.txt`, `python -m playwright install chromium`, then the commands in [check/README.md](../check/README.md).

## Release

1. Every change gets a pull request. It merges only after review, when Matt says so. Matt's OK to merge is also the OK to publish, because a merge into `main` updates the [web version](https://mmbares.github.io/cat-game/) once all checks pass there.
2. When the checks on `main` are green, update the pinned Claude artifact as the [README](../README.md#latest-build) says, without asking again. Skip it if nothing in the game changed. If you can't, say that it is still to do.

Never publish from a branch or make a second artifact. Setup, phones and offline play: [mobile guide](mobile-deployment.md).
