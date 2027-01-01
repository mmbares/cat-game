# Design checks for new layouts and moves

Written for AI agents. Each check ends with something to write down, because "I considered it" cannot be reviewed. Put the answers in the issue or PR, a line or two each. Use only the group that fits the task.

These add to the level design guide in the game plan, which already covers forgiveness, level shape, difficulty and what the player can see ahead. If they disagree, the guide and Matt's decisions win. Do not use them to reopen an approved level.

An agent can measure reach, timing and order. It cannot know that something is fun, clear or cozy. Call those guesses, and let Matt or a [playtest](playtesting.md) answer them.

## When planning a layout

1. **Label the route.** Give every section one job from the guide's level shape (open, introduce, practice, twist, breathe, peak, payoff) and one feeling, such as curious, tense or restful. A section with no job, or the same job done the same way twice, is the first thing to cut. Mark where the [four steps](level-design.md#one-idea-in-four-steps) fall: introduce, develop, twist, conclude. If one is missing, say why. *Write:* section, job, step, feeling, and the object that does it.
2. **Make the twist change how the move is used.** A wider gap is more practice, not a twist. A twist makes the player think about the move differently. *Write:* what the player believes about the move before the twist, and after it.
3. **Go from sheltered to open to sheltered.** Rest spots feel tucked in, such as under a table or behind a chimney, with the next stretch in view. Pass through somewhere tight just before a big space. The shelter must belong there. *Write:* where each rest spot is and what can be seen from it.
4. **Steer without signs.** When players might go the wrong way, try these in order: show the goal, light the way, shape the room, let a small reaction draw the eye, use a sound. Block the way only if those fail, with something that belongs there. *Write:* what the player's eye goes to first on entering each room.
5. **Leave room for a second way.** Where it fits, let one section be crossed in two ways: an obvious one, and a quicker or cleverer one. Both must work in the level check. *Write:* where it is, or why there is none.

## When the plain shapes are playable

6. **Compare the planned curve with the built one.** Follow the saved run and list the hard moments in order, counting jumps, climbs, bounces, wall kicks and timing. The hardest should come about three quarters of the way through, and the first obstacle should be easy. Passing the difficulty limits does not show this, because they only look at the hardest single jump. *Write:* how far through the level the hardest moment comes, and what it is.
7. **Design the miss.** Players spend a lot of time missing, so a miss gets as much care as a landing. For each hard moment:
   - *Near miss:* if it looked like a landing, it should be one (check 13).
   - *Clear miss:* the player can see why, such as too early, too short or the wrong way.
   - *The fall:* the cat lands somewhere that belongs there and can try again within seconds, never after a blank wait.
   - *The feeling:* a miss can be funny, and it never mocks the player.

   *Write:* what the player sees, where the cat lands, and the seconds lost.
8. **Look again as a stranger.** Go room by room through real screenshots, not the level file. What stands out first? What looks climbable but isn't? What repeats, and does it always mean the same thing? *Write:* the three weakest spots, even if every check passes.

## When adding or retuning a move

9. **Play it as a toy first.** Put it in `testroom` among varied objects and let Matt play with no goal. If it is not fun there, fix the move before designing around it. *Write:* what Matt said.
10. **Answer every action at once.** The player should see and hear a response within 0.1 seconds. Motion, sound and particles should all suit the same weight: a mug is light and sharp, a plank is slow and heavy. *Write:* action, what is seen, what is heard.
11. **Widen the window.** Late presses, early presses and near misses should all count. *Write:* how early, how late and how far off the player can be.
12. **Describe a jump before tuning it.** For ordinary level work, move the platform, not the physics. Change shared movement only in a task where Matt asks for it. First agree on the jump's height, distance and time to the top, then change the numbers to match and measure the result. Recheck every level in both engine versions, look for new shortcuts, and make new saved runs, because they replay exact button presses. *Write:* target and measured result.
13. **Make the picture and the landing agree.** Judge a landing by the drawn cat, not only by the collision numbers. Jump at the edge of a ledge with slightly early, late, short and long presses, and look at every miss where the front paws were over the ledge. Fix it in the movement or the picture, not by nudging one platform. *Write:* how many jumps that looked made were missed, before and after.

   Measured on 2026-12-31, before the fix: a landing counted up to 8 pixels ahead of the cat's middle, but the falling picture's front paws reach 18 and the rising picture's reach 24 or more. While rising, the front paws are also drawn about 13 pixels above the height that counts. So the cat could look as if it had made a jump that it missed. Now the front paws catch an edge up to 14 pixels ahead and 6 below while the cat falls toward it, and `node check/paws.js` keeps the two in step: misses that looked made went from 21.5% to 3.4%. Bounce cloth and washing lines have no catch.

## When building a trial version or answering feedback

14. **One question per trial.** Say what the trial should answer, try the riskiest part first, and leave out polish that doesn't affect the answer. Throwing it away afterwards is a good result. *Write:* the question, then the answer.
15. **Restate the problem before fixing it.** When Matt says something feels wrong, write what the player experiences and the likely cause, then fix that cause. If he suggests a fix, do it, and say so if the cause seems to be elsewhere. *Write:* problem, cause, fix.
16. **Change one thing at a time when tuning by feel.** Otherwise nobody can tell which change helped. *Write:* the old and new value.

## Sources

None of the books was available in full, and web pages were read through a tool that summarizes them. Check the original before relying on a detail. Checks 8, 13 and 16, and the "write" lines, are this project's own working practice.

| Checks | Idea from | How it was read |
|---|---|---|
| 1, 2 | Koichi Hayashida's stage structure, [quoted by Nintendo Life](https://www.nintendolife.com/news/2012/04/super_mario_3d_land_director_shares_level_design_inspirations), and the Game Maker's Toolkit video on Super Mario 3D World, [summarized by GIGAZINE](https://gigazine.net/gsc_news/en/20160920-super-mario-3d-world-4-step-level-design) | Secondhand |
| 1, 8 | Christopher Totten, [excerpts from *An Architectural Approach to Level Design*](https://gamedeveloper.com/design/excerpts-from-an-architectural-approach-to-level-design): marking moments on a map, each with its own feeling, and questions for studying a space | Author's excerpt |
| 3 | Christopher Totten, [Designing Better Levels Through Human Survival Instincts](https://gamedeveloper.com/design/designing-better-levels-through-human-survival-instincts) | Author's article |
| 4 | Jesse Schell, [Lens of Indirect Control](https://gamefroot-developer.gitbooks.io/jesse-schell-the-art-of-game-design-lenses-1-to-1/content/072.html). The order is ours | Secondhand |
| 5 | Maddy Thorson's GDC 2017 talk on designing Celeste, [described in this article](https://medium.com/swlh/how-to-design-breathtaking-2d-platformer-levels-e8a261cdac93) | Secondhand |
| 6 | Jesse Schell, [Lens of the Interest Curve](https://gamefroot-developer.gitbooks.io/jesse-schell-the-art-of-game-design-lenses-1-to-1/content/061.html). Three quarters is from our guide | Secondhand |
| 7, 9, 10 | Steve Swink, [Principles of Virtual Sensation](https://www.gamedeveloper.com/design/principles-of-virtual-sensation) | Author's article, not his book |
| 10 | The 0.1 seconds is from a [review of Swink's *Game Feel*](https://lizengland.com/blog/review-game-feel-by-steve-swink/) | Secondhand |
| 11 | Maddy Thorson, [Celeste & Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html) | Author's article |
| 12 | Kyle Pittman's GDC 2016 talk [Building a Better Jump](https://gdcvault.com/play/1023148/) | Session description only |
| 9, 14, 15 | Jesse Schell's prototyping tips and problem statement lens, in [Ted Neward's reading notes](https://research.tedneward.com/reading/gamedev/art-of-game-design/index.html) | Secondhand |
| 14 | Game Maker's Toolkit, [What's the point of prototyping?](https://gmtk.substack.com/p/whats-the-point-of-prototyping) | Author's article |
