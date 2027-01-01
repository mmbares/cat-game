# Level design and gameplay rules

The [approved game plan](https://claude.ai/artifact/1EveYW9Wvnd6idGLd6JCCH) supplies the current level plan and detailed guide. Read it before design work, including home objects and places. Do not invent designs when the plan is inaccessible; use approved task decisions only. Update the plan when Matt decides. [check/guide.js](../check/guide.js) encodes difficulty and teaching progression.

- Goal: a cozy desktop 2D platformer about exploring the cat's home, then the city, with a moderately challenging main route and optional expert levels. Focus on the first area's eight levels; teach one new move per level. Keep movement plus one jump button and the existing browser engine, keyboard and controller.
- Furnish logically laid-out, realistically spaced rooms first. Every platform, barrier, shelf and knock-off must have a believable purpose. Avoid bare shelves, clutter, and long runs of identical furniture. Tiny cat perches are fine; let surfaces read naturally without painted-on markers.
- Give levels height and indoor/outdoor flow through windows that work both ways. Sills are generally thin unless their construction justifies more depth; open windows may be full, half-open or cracked for squeezing. No invisible edge barriers, excessive empty stretches or punitive falls. Include one or two small reactions to the cat per level, such as a bird flying away.
- Match Breakfast time, Out the window and Over the rooftops. Depth returns all lean in the same direction; keep interior and exterior scale consistent with the cat. Buildings must be solid roof-to-street, with roof, walls, windows and skylights using consistent axes. Furniture must be a coherent 3D solid, not overlapping flat parts. Inspect all joins, edges, clipping, foreground occlusion (especially the right sides of objects), floating parts and recognizability. Knocked objects must actually fall.
- When iterating on disliked art or design, show a few distinct options and recommend one if exploring alternatives. Do not reintroduce rejected ideas. If repeated visual defects recur, explain the underlying cause and remove the conflicting paint passes, not just the symptom.

## Environmental art direction

Consult the [environmental art direction guide](environment-art-direction.md) when choosing a setting, building architecture or planning outdoor composition. Record reference IDs and the lessons applied in each design preflight. These references inspire original places, not new mechanics or changes to approved geometry.

## Mechanics and approved limits

Move plus one jump button. No enemies; knock-offs are the only collectibles; each level ends at a plain open glowing box. Red and cream stripes mean bounce, and nothing else. New moves: knock it into place, squeeze and wall kick. No pounce, rolling ladders, moving buses/trucks, zoomies, sunbeam jumps, tipping, swinging or rolling on top of things. Match existing desktop, controller and touch play. Preserve approved levels and do not retune mechanics in painting work.

## Design checks from outside reading

These add to the level design guide in the game plan, which already covers forgiveness, level shape and difficulty. They are for new layouts and new moves; do not use them to reopen an approved level. Sources are listed [below](#sources-for-the-design-checks).

- **Label the route.** Give every section of a layout one job from the guide's level shape: open, introduce, practice, twist, breathe, peak or payoff. Name the object that does it, such as "twist: the same vent, but it comes out above the room". A section with no job, or the same job done the same way twice, is the first thing to cut.
- **Make the twist change how the move is used.** A wider gap is more practice, not a twist. A twist asks the player to think about the move differently, and the last stretch lets them show they have learned it.
- **Play a new move as a toy first.** Before a new or retuned move goes into a level, put it in `testroom` among varied objects and let Matt play with no goal. If it is not fun there, fix the move before designing around it. Every action needs an immediate response the player can see and hear, with weight that suits the object.
- **Describe a jump before tuning it.** Movement is settled: move the platform, not the physics. If Matt asks for a retune or a new jump, first agree on its height, distance and time to the top, then change the numbers to match and let the level check measure the result. Any change to shared movement means rechecking every level in that engine version.
- **Widen the window on every new move.** For each new move, write down how early, how late and how far off the player can be and still succeed. Late presses, early presses and near misses should all count.
- **Go from sheltered to open to sheltered.** Put rest spots somewhere that feels tucked in, such as under a table, in a window or behind a chimney, with the next stretch in view. Pass through somewhere tight just before a big space, so it feels bigger. The shelter must still be something that belongs there.

## Deliver a blockout

1. Read the current issue, game plan, approved layout, level definition, demo and corresponding rules. Furnish a believable place before finding the route. If exploring alternatives, present distinct options and recommend one.
2. Start with the applicable plain-shape template documented in the [level check guide](../check/README.md). Define the level's rules and one introduced mechanic; make barriers visible and routes recoverable. Label the route as described above.
3. Test reachability, saved run, difficulty, and browser behavior. Inspect actual gameplay and document LOOK advisories. Offer Matt a [playtest](playtesting.md) while changes are still cheap. Obtain layout approval before painting.
4. Hand off the exact approved commit, level folder, geometry/collision/anchor invariants, title, mechanic, source paths, demo/test output and open defects. Keep blockout and painter work on their own branches and coordinate any geometry change.

## Sources for the design checks

None of the books was available in full. "Author's article" means the author's own article or excerpt was read through a tool that summarizes pages. "Secondhand" means only someone else's account or a session description was available. Check the original before relying on a detail.

- Label the route, and the twist: Koichi Hayashida's stage structure, [quoted by Nintendo Life](https://www.nintendolife.com/news/2012/04/super_mario_3d_land_director_shares_level_design_inspirations). Secondhand, as is the Game Maker's Toolkit video on Super Mario 3D World, through [GIGAZINE's summary](https://gigazine.net/gsc_news/en/20160920-super-mario-3d-world-4-step-level-design).
- New move as a toy, and immediate response: Steve Swink's articles [Principles of Virtual Sensation](https://www.gamedeveloper.com/design/principles-of-virtual-sensation) and [Game Feel: The Secret Ingredient](https://www.gamedeveloper.com/design/game-feel-the-secret-ingredient). Author's articles, not his book *Game Feel*.
- Describe a jump first: Kyle Pittman's GDC 2016 talk [Building a Better Jump](https://gdcvault.com/play/1023148/). Secondhand, from the session description.
- Widen the window: Maddy Thorson, [Celeste & Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html). Author's article.
- Sheltered to open: Christopher Totten, [Designing Better Levels Through Human Survival Instincts](https://gamedeveloper.com/design/designing-better-levels-through-human-survival-instincts) and [excerpts from *An Architectural Approach to Level Design*](https://gamedeveloper.com/design/excerpts-from-an-architectural-approach-to-level-design). Author's article and excerpt.
