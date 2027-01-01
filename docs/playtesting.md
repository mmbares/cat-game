# Playtesting

The level check proves a level can be finished. It cannot tell whether the level is clear, fair or fun. Somebody who has never seen it can. Matt decides whether and when to run a playtest, and who plays. An AI cannot stand in for the player, and must never report a playtest that did not happen.

Best times: when a layout works in plain shapes, before painting; and when a level is painted, before the next one builds on it.

## Before

Write these down in a few lines:

1. **Why:** one question the test should answer, such as "Do people notice the vent without help?"
2. **Who:** someone who has not seen this level. Note whether they play platformers often.
3. **Where:** the build or link, and keyboard, controller or touch.
4. **What to watch for:** two or three places in the level where the answer will show.
5. **How:** watching in person, a screen share, or a recording they agreed to.

## During

Say only "Get to the glowing box." Do not explain the controls, hint or defend the design. Note where the player stops, turns back, falls twice in the same place, tries something the cat cannot do, or asks what something is. Note smiles too.

## After

Ask neutral questions. "Was that jump too hard?" suggests its own answer.

- What was the most frustrating moment?
- What was your favorite moment?
- Was there anything you wanted to do but couldn't?
- If you had a magic wand, what would you change, add or remove?
- What were you doing in the game?
- How would you describe it to a friend?

## Use the result

- Trust what the player did over what they said, and fix the cause rather than adding a hint.
- One player's trouble is a clue. The same trouble in several players is a problem to fix.
- Propose the smallest change that answers the question, and get Matt's OK before changing an approved layout. Test again with someone new, because the first player now knows the way.
- The difficulty limits in [check/guide.js](../check/guide.js) are starting values. Playtests are the reason to change them, with Matt's OK.

Record the result in the level's issue or PR. This repository is public: write "Player 1", and leave out names, ages, contact details, photos and recordings.

    Question:
    Build and commit:
    Player 1: plays platformers often / sometimes / never; keyboard / controller / touch
    Where they stopped, turned back or fell twice:
    What they enjoyed:
    Answer to the question:
    Change proposed, and Matt's decision:

## Sources

- The five planning questions come from Jesse Schell's [Lens of Playtesting](https://gamefroot-developer.gitbooks.io/jesse-schell-the-art-of-game-design-lenses-1-to-1/content/091.html), read secondhand on a page that reproduces the lens. His book *The Art of Game Design* was not available in full.
- The questions for the player are adapted from [Schell Games' playtest guide](https://schellgames.com/blog/the-definitive-guide-to-playtest-questions-for-video-game-playtesters).
- Watching without helping was already a step in the game plan. The rest is this project's own working practice.
