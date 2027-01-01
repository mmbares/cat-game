# Level design and gameplay rules

The [approved game plan](https://claude.ai/artifact/1EveYW9Wvnd6idGLd6JCCH) supplies the current level plan and detailed guide. Read it before design work, including home objects and places. Do not invent designs when the plan is inaccessible; use approved task decisions only. Update the plan when Matt decides. [check/guide.js](../check/guide.js) encodes difficulty and teaching progression.

- Goal: a cozy desktop 2D platformer about exploring the cat's home, then the city, with a moderately challenging main route and optional expert levels. Focus on the first area's eight levels; teach one new move per level. Keep movement plus one jump button and the existing browser engine, keyboard and controller.
- Furnish logically laid-out, realistically spaced rooms first. Every platform, barrier, shelf and knock-off must have a believable purpose. Avoid bare shelves, clutter, and long runs of identical furniture. Tiny cat perches are fine; let surfaces read naturally without painted-on markers.
- Give levels height and indoor/outdoor flow through windows that work both ways. The sill of a window the cat goes through is an 18-pixel landing, so the cat stands on it with its paws together, and the wall under it is no thicker where the cat is (see the sills in `level7/level.js`). Only a ledge that carries something, such as the one for the washing line, is deeper; open windows may be full, half-open or cracked for squeezing. No invisible edge barriers, excessive empty stretches or punitive falls. Include one or two small reactions to the cat per level, such as a bird flying away.
- Match Breakfast time, Out the window and Over the rooftops. Depth returns all lean in the same direction; keep interior and exterior scale consistent with the cat. Buildings must be solid roof-to-street, with roof, walls, windows and skylights using consistent axes. Furniture must be a coherent 3D solid, not overlapping flat parts. Inspect all joins, edges, clipping, foreground occlusion (especially the right sides of objects), floating parts and recognizability. Knocked objects must actually fall.
- When iterating on disliked art or design, show a few distinct options and recommend one if exploring alternatives. Do not reintroduce rejected ideas. If repeated visual defects recur, explain the underlying cause and remove the conflicting paint passes, not just the symptom.

## Rooms and buildings

- Every house with more than one floor shows stairs people could use, but the cat never plays through a stairwell. Keep stairs behind a shut door or out of reach. Never draw stairs or a doorway with no space behind it for where it leads.
- Make the side of a building deep enough to suggest more rooms or stairwells behind the visible ones.
- Windows on the same floor line up. Use plain wall above doors, unless the cat's route needs an opening there. No skylights between rooms.
- Curtains hang only at windows to the outside, never in a doorway or on an inside wall. Indoors, climb other things: a cat tower, a tall potted plant, a bunk bed ladder or pipes.
- Where a yard ends, close it with the broad old spruce (`art/spruce.py`), which the cat can't move through. Thin, jagged evergreens are banned from every level.
- Nothing in the little free library alley in Over the rooftops overlaps anything else. Keep it that way.

## The cat and the things around it

- The cat never comes up through a tabletop. It jumps up in front of tables, chairs, shelves and cupboards and lands on top. Couches, beds and boxes are solid. Whatever is nearer than the cat is drawn over it, and walls hide it inside doors and vents.
- Ways through walls, such as vents, stay hidden until the cat enters, with an entrance people can recognize. Open gaps, such as under a couch, always stay visible.
- Things to knock into place stand crooked and rock more as the cat comes near. They fall only when touched, block the cat until they land, and never teleport it. Sparkles mean knock-offs only.
- Knock-offs fit the place: paint cans and a measuring tape in a house being renovated, not flower pots and coffee cups.

## Environmental art direction

Consult the [environmental art direction guide](environment-art-direction.md) when choosing a setting, building architecture or planning outdoor composition. Record reference IDs and the lessons applied in each design preflight. These references inspire original places, not new mechanics or changes to approved geometry.

## Mechanics and approved limits

Move plus one jump button. No enemies; knock-offs are the only collectibles; each level ends at a plain open glowing box. Red and cream stripes mean bounce, and nothing else. New moves: knock it into place, squeeze and wall kick. No pounce, rolling ladders, moving buses/trucks, zoomies, sunbeam jumps, tipping, swinging or rolling on top of things. Match existing desktop, controller and touch play. Preserve approved levels and do not retune mechanics in painting work.

## Start a new level

Matt approves each step before the next one begins. Nothing playable is built before step 3.

1. **Themes.** Propose a few structural themes, meaning the shape of the journey, such as starting in the basement, climbing to an upper bedroom from outside, or starting in a house and climbing outside. Give each a simple sketch. Matt picks one.
2. **Layouts.** Draw four different layouts of that theme as pictures, with each section labeled by its job (see the design checks below). Matt picks one.
3. **Plain shapes.** Build it as described below. Matt plays it and approves the layout.
4. **Painting.** Only after that approval.

Every level has its own signature: a place, a mood (time of day, light and weather) and one memorable feature that no other level uses. The game plan lists them. Avoid another cutaway house on the right with a yard on the left under a plain blue sky.

## Design checks from outside reading

These add to the level design guide in the game plan, which already covers forgiveness, level shape and difficulty. They are for new layouts and new moves; do not use them to reopen an approved level. Sources are listed [below](#sources-for-the-design-checks).

- **Label the route.** Give every section of a layout one job from the guide's level shape: open, introduce, practice, twist, breathe, peak or payoff. Name the object that does it, such as "twist: the same vent, but it comes out above the room". A section with no job, or the same job done the same way twice, is the first thing to cut.
- **Make the twist change how the move is used.** A wider gap is more practice, not a twist. A twist asks the player to think about the move differently, and the last stretch lets them show they have learned it.
- **Play a new move as a toy first.** Before a new or retuned move goes into a level, put it in `testroom` among varied objects and let Matt play with no goal. If it is not fun there, fix the move before designing around it. Every action needs an immediate response the player can see and hear, with weight that suits the object.
- **Describe a jump before tuning it.** For ordinary level work, move the platform, not the physics. Matt is open to revisiting movement at some point, but only as its own task that he starts. Then, or for a new jump, first agree on its height, distance and time to the top, then change the numbers to match and let the level check measure the result. Any change to shared movement means rechecking every level in that engine version.
- **Widen the window on every new move.** For each new move, write down how early, how late and how far off the player can be and still succeed. Late presses, early presses and near misses should all count.
- **Go from sheltered to open to sheltered.** Put rest spots somewhere that feels tucked in, such as under a table, in a window or behind a chimney, with the next stretch in view. Pass through somewhere tight just before a big space, so it feels bigger. The shelter must still be something that belongs there.

## Deliver a blockout

1. Read the current issue, game plan, approved layout, level definition, demo and corresponding rules. Furnish a believable place before finding the route. For a new level, first complete steps 1 and 2 above.
2. Start with the applicable plain-shape template documented in the [level check guide](../check/README.md). Define the level's rules and one introduced mechanic; make barriers visible and routes recoverable. Keep the route labels up to date.
3. Test reachability, saved run, difficulty, and browser behavior. Inspect actual gameplay and document LOOK advisories. Offer Matt a [playtest](playtesting.md) while changes are still cheap. Obtain layout approval before painting.
4. Hand off the exact approved commit, level folder, geometry/collision/anchor invariants, title, mechanic, source paths, demo/test output and open defects. Keep blockout and painter work on their own branches and coordinate any geometry change.

## Sources for the design checks

None of the books was available in full. "Author's article" means the author's own article or excerpt was read through a tool that summarizes pages. "Secondhand" means only someone else's account or a session description was available. Check the original before relying on a detail.

- Label the route, and the twist: Koichi Hayashida's stage structure, [quoted by Nintendo Life](https://www.nintendolife.com/news/2012/04/super_mario_3d_land_director_shares_level_design_inspirations). Secondhand, as is the Game Maker's Toolkit video on Super Mario 3D World, through [GIGAZINE's summary](https://gigazine.net/gsc_news/en/20160920-super-mario-3d-world-4-step-level-design).
- New move as a toy, and immediate response: Steve Swink's articles [Principles of Virtual Sensation](https://www.gamedeveloper.com/design/principles-of-virtual-sensation) and [Game Feel: The Secret Ingredient](https://www.gamedeveloper.com/design/game-feel-the-secret-ingredient). Author's articles, not his book *Game Feel*.
- Describe a jump first: Kyle Pittman's GDC 2016 talk [Building a Better Jump](https://gdcvault.com/play/1023148/). Secondhand, from the session description.
- Widen the window: Maddy Thorson, [Celeste & Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html). Author's article.
- Sheltered to open: Christopher Totten, [Designing Better Levels Through Human Survival Instincts](https://gamedeveloper.com/design/designing-better-levels-through-human-survival-instincts) and [excerpts from *An Architectural Approach to Level Design*](https://gamedeveloper.com/design/excerpts-from-an-architectural-approach-to-level-design). Author's article and excerpt.
