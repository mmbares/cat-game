# Cat Game: shared AI instructions

For Claude and ChatGPT. Matt owns design decisions and every merge. Claude mainly designs levels and gameplay; ChatGPT mainly paints. Read this file once per task, then only the row that fits.

| Task | Read |
|---|---|
| Small art fix: one object or area looks wrong | [Painting guide](art/PAINTING-GUIDE.md), its first part only |
| Redesign an object, or paint a room or level | [Painting guide](art/PAINTING-GUIDE.md), all of it |
| Level design or gameplay | [Level design](docs/level-design.md). For a new layout, move or retune also the [design checks](docs/design-checks.md) |
| Code, checks, release | [Development](docs/development-workflow.md) |
| Playtest | [Playtesting](docs/playtesting.md) |

Everything else in `docs/` and the other READMEs is for looking things up. Don't read it in advance, and don't reread a file that hasn't changed.

## Start

1. Work from the newest `main`, on a branch of your own (`claude/<task>` or `chatgpt/<task>`). These rules on `main` win over an older copy on a branch.
2. Read the request, and its issue if it has one. Look whether an open pull request touches the same files. Never overwrite or reset someone else's work; if it conflicts, say so and stop.
3. If a missing decision would change scope, layout or release, ask Matt first. Don't make up decisions. The [game plan](https://claude.ai/artifact/1EveYW9Wvnd6idGLd6JCCH) is the authority on design: read it before design work, update it when Matt decides something, and say so if you can't open it.

## Always

- **Every change gets a pull request.** Commit, push and open it without asking, and keep unrelated changes out. **Nothing merges until it has been reviewed and Matt says so.** Never push to `main`. A merge publishes the game, and Matt's OK to merge also covers updating the pinned Claude artifact ([how](docs/development-workflow.md#release)).
- GitHub runs the checks. Look at your change in the game yourself, push, and read only what the report says failed or needs a look. Never skip or weaken a check, and never call one passed that didn't run. Passing checks say nothing about how the art looks.
- Change only what was asked. Mechanics, layout, camera, cat size, collisions, sprite anchors and collectibles stay as approved, and art work never changes them. Plain shapes come before paint, and Matt approves the layout in between. Red and cream stripes mean bounce and nothing else.
- This repository is public. Keep personal photos, research pictures, private evidence and passwords out of files, issues, pull requests and CI. The only exception is the five pictures in [docs/art-inspiration/urban](docs/art-inspiration/urban/README.md), which never go into the game. Don't commit `out/`.
- **Stop and tell Matt** when a small job grows: it needs another object, layout, light or shared code, the second try still looks wrong, or an unrelated problem needs real work. Say why, and what it would take.

## Hand over

In the pull request: what was wrong or wanted, what changed, what you looked at, and what is still open. For art, show Matt the before and after pictures in your reply too, big enough to judge on a phone ([how](art/PAINTING-GUIDE.md#small-fix)). If you stop halfway, add the commit and the next step. Say what you couldn't do. Use the model Matt picked, and don't claim one you can't switch to.
