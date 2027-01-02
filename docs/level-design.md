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
- The cat squeezes flat only under doors and through vents, and never in the same place as a climb inside a wall. A vent sits just above the baseboard or up near the ceiling, never halfway up a wall. The gap under a door is short, in a wall of normal thickness.
- No hatches, holes or hanging ropes between the floors of a home. The cat changes floors outside, or where a room really is two floors high. A drainpipe can only be on the left side of a building, the side people can see.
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
2. **Layouts.** Draw four different layouts of that theme as pictures, with the four steps below marked and each section labeled by its job (see the [design checks](design-checks.md)). Matt picks one.
3. **Plain shapes.** Build it as described below. Matt plays it and approves the layout.
4. **Painting.** Only after that approval.

Every level has its own signature: a place, a mood (time of day, light and weather) and one memorable feature that no other level uses. The game plan lists them. Avoid another cutaway house on the right with a yard on the left under a plain blue sky.

## One idea in four steps

Matt's rule for every level that teaches something: take the level's one new idea through these four steps, in order. They are the backbone of the level shape in the game plan.

| Step | What happens | Part in the game plan |
|---|---|---|
| 1. Introduce | The player meets the idea where a miss costs little or nothing | Introduce |
| 2. Develop | The same idea gets harder, and a miss now has a real cost (seconds, not progress) | Practice |
| 3. Twist | Something makes the player use the idea in a way they didn't expect | Twist |
| 4. Conclude | One last chance to show they have mastered it, near the box | Peak, then the payoff |

The twist must change how the player thinks. A wider gap is step 2 again. The later steps still follow the difficulty limits, and every step needs a believable place first.

Example for wall kicks: two close walls over a floor; a taller shaft over a drop; one wall is an open window, so the cat kicks off the other and slips inside; a last climb to the glowing box, with a knock-off on the way. This is an illustration, not a change to the approved level 7.

A level that teaches nothing new, like Over the rooftops, skips steps 1 and 2 and combines more in step 3. Do not reopen approved levels to fit this.

## Design checks

For a new layout, a new move or a retune, work through the [design checks](design-checks.md). They turn ideas from game design books and talks into steps with something to show for each. Skip them for art fixes and small corrections.

## Deliver a blockout

1. Read the current issue, game plan, approved layout, level definition, demo and corresponding rules. Furnish a believable place before finding the route. For a new level, first complete steps 1 and 2 above.
2. Start with the applicable plain-shape template documented in the [level check guide](../check/README.md). Define the level's rules and one introduced mechanic; make barriers visible and routes recoverable. Keep the route labels up to date.
3. Run `node check/check.js <folder>` while you build; GitHub repeats it with the browser test. Play it, and say what you make of each LOOK in the report. Offer Matt a [playtest](playtesting.md) while changes are still cheap. Obtain layout approval before painting.
4. Hand off the exact approved commit, level folder, geometry/collision/anchor invariants, title, mechanic, source paths, demo/test output and open defects. Keep blockout and painter work on their own branches and coordinate any geometry change.
