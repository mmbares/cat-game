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

## Deliver a blockout

1. Read the current issue, game plan, approved layout, level definition, demo and corresponding rules. Furnish a believable place before finding the route. If exploring alternatives, present distinct options and recommend one.
2. Start with the applicable plain-shape template documented in the [level check guide](../check/README.md). Define the level's rules and one introduced mechanic; make barriers visible and routes recoverable.
3. Test reachability, saved run, difficulty, and browser behavior. Inspect actual gameplay and document LOOK advisories. Obtain layout approval before painting.
4. Hand off the exact approved commit, level folder, geometry/collision/anchor invariants, title, mechanic, source paths, demo/test output and open defects. Keep blockout and painter work on their own branches and coordinate any geometry change.
