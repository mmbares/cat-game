# Environmental art direction: home street and city

Owner-supplied inspiration set, 2026-12-30. This guide translates the five images into reusable visual and architectural principles for original Cat Game levels. It does not authorize changes to existing layouts, mechanics, scale, level order, or approved artwork. Later city areas remain exploratory until approved in the [game plan](https://claude.ai/artifact/1EveYW9Wvnd6idGLd6JCCH).

**Visual target:** a cozy, lived-in, detailed pixel-painted neighborhood at cat scale: warm masonry, weathered timber and painted joinery, cool slate and glass, leafy streets, quiet domestic activity, and natural light that makes each place feel like a distinct moment in the day.

## Reference hierarchy

1. The approved game plan and [level design rules](level-design.md) control place, route, mechanics and difficulty. Current approved level data controls geometry and scale.
2. Breakfast time, Out the window and Over the rooftops are project-owned style anchors; use the exact approved crops and scene-specific light in the [reference register](art-reference-register.md). The [painting guide](../art/PAINTING-GUIDE.md) governs how to achieve that finish.
3. The five inspiration images inform architecture, composition, palette relationships and atmosphere only. They are not approved production art or visual-acceptance baselines. Research the real construction independently where needed. Draw original assets, layouts and fictional signage rather than tracing or reconstructing a reference.

The five original owner-supplied images are stored in the [visual reference gallery](art-inspiration/urban/README.md), at Matt’s explicit direction on 2026-12-30. They are described by the owner as publicly available; several show Dreamstime watermarks. Original source URLs, creators and redistribution licenses were not independently verified. Public availability is not a license claim. Preserve the images and visible provenance marks unaltered, use them only for visual guidance, and never include them in runtime assets, CI artifacts, Pages, the packed game or released artwork. This exception applies to U01-U05 only; keep other research imagery and private evidence out of public GitHub.

## Inspiration index

| ID / reference | Learn from it | Do not copy |
|---|---|---|
| [U01](art-inspiration/urban/01-neighborhood-street.png) Neighborhood street | Alternating low brick buildings and narrow plots, roof heights, chimney pots, projecting shop details; trees and lamps break long runs. Cool blue sky and warm sunlit brick. | Exact façades, cars, signage or composition. Parked vehicles only, and only where the approved level needs them. |
| [U02](art-inspiration/urban/02-masonry-rowhouses.png) Masonry rowhouses | Repeated vertical window bays, aligned floor levels, slate dormers, brick and buff stone trim, differentiated entrances and substantial street trees. | Exact streetscape, uniformly identical houses, or front-on elevation as a substitute for our cutaway depth. |
| [U03](art-inspiration/urban/03-ivy-service-alley.png) Ivy service alley | Real service doors, downpipes, paving joints, masonry returns, ivy rooted at walls, warm direct light against cool shade. Narrow space with an intelligible destination. | Vanishing-point projection, inaccessible perspective depth, arbitrary climbable pipes or implied collision boundaries. |
| [U04](art-inspiration/urban/04-canopied-intersection.png) Canopied intersection | Layered foliage masses, streets and stoops in relation to buildings, sun filtering through trees, deep cool cast shadows, bright openings and quiet visual glimpses beyond. | Elevated/overhead camera, exact street plan, foreground leaves that conceal the cat or its landing. |
| [U05](art-inspiration/urban/05-warm-shopfronts.png) Warm shopfronts | Historic mixed-use shops: stone trim, dormer windows, iron railings, planter boxes, warm window interiors contrasting with slate rooftops and evening sky. | Exact storefronts or lettering, a flat façade with no interior depth, or red/cream decorative stripes on non-bouncing elements. |

## Shared visual language

| Topic | Rule for Cat Game |
|---|---|
| Architecture | Build each entire solid from foundation to roof. Design a believable floor plan, human access, window/door reveals, thick walls, functional roofs and services. Align same-floor windows; make dormers, skylights, chimneys and parapets structurally credible. Avoid endless identical façades. |
| Projection and scale | Use our side-on dollhouse projection, with parallel structural returns rising left (or descending right), horizontal fronts and vertical uprights. Match the approved level's measured returns and door/cat scale; the game plan specifies a 3:1 depth axis for buildings. Never import an overhead or vanishing-point camera from U03/U04. Show the street below solid buildings, not a walkable path through solid façade. |
| Materials | Red/brown brick and pale mortar, buff limestone and trim, slate/charcoal roofing, deep painted timber, wrought iron, cool glass and layered greens can share the same world. Register courses and repeated details in world coordinates; change the material palette by building use, age and mood, not randomly. |
| Light and weather | Give each level its approved time of day and weather. Separate warm sun/interior lamp light from cooler sky/shade; cast shadows, diffuse bounce light, reflections and contact shading must agree on the same surfaces. Make pooled light and darker alley interiors readable without flattening contrast. Wet surfaces in rainy scenes can reflect windows selectively; keep their edges and silhouettes readable. |
| Vegetation | Group foliage into irregular masses with individual leaf clusters near the playable plane. Show trunks, branching/taper and soil/root contact. Plant trees where there's growing room, ivy on a real substrate, planters on believable supports. Keep branches visible at landings and foreground foliage clear of the route. |
| Level composition | Build a believable streetscape first: street/sidewalk, doorstep or yard, shop or home, upper rooms and roof, service alley where appropriate. Break repeated architecture with useful height changes, greenery, entrances or roof breaks. Compose each camera view with a clear next landing, a quiet rest zone and a distinct feature. |
| Detail hierarchy | Reserve the sharpest edges, texture contrast and silhouettes for gameplay objects; quieter values and simplified details for distant buildings and decorative foliage. Use materials and lighting, not artificial platform outlines. Keep all three cats legible in each mood; use masks for nearby solid geometry so the cat never clips through it. |

## Apply to levels, without changing approved layouts

| Level / area | Useful refs | Direction to explore within approved scope |
|---|---|---|
| 1-2: Breakfast time / Out the window | U01, U04 | Coherent residential exterior glimpses, natural garden lighting, layered background foliage; retain their approved interior identity and distinct daylight. |
| 3-5: Curtain call / Behind the walls / The hollow house | U01, U02, U03 | Neighbor houses with coherent roof-to-street construction, consistent windows and functional service features; respect each approved mood and layout. |
| 6: The box in the window (working name) | U05 primary; U02 secondary | Historic storefront and upper residences, contrasting stone/brick, lit display behind the glazing, original fictional signs, justified awnings and a credible rear service entrance. Bounce cloth only where specified by the approved layout; other awnings solid colors or a clearly different pattern. Preserve the visible goal, existing plan and after-closing mood. Block out and obtain approval before painting. |
| 7: The rainy gap | U02, U03, U04 | Urban masonry, apartment window rhythm, deep service alleys, visible pipe fixings, warm windows against cool rainy shadows. Adapt lighting to the existing rainy evening mood, not the sunshine in the images. Preserve wall-kick surfaces and routes. |
| 8: Over the rooftops | U01, U02, U04 | Varied rooflines, chimneys, distant skyline and dense but quiet vegetation, with the approved sunset and washing-line setting. |
| Later Main Street / downtown / park edges | U01-U05 | A shared material vocabulary, distinctive shop and apartment façades, connected yards and lanes, layered greenery. Inspiration only; no new levels or mechanics are approved here. |

## Translate inspiration into gameplay

- Start with the approved place and a short design brief: location, mood, memorable feature, taught mechanic, two or three reference IDs and what each contributes. Use the game plan's Home objects and Places tabs for plausible object sizes/uses.
- Lay out a real place, then find the cat route. Useful candidates include thin supported sills, planter rims, fence posts, stoops, benches, parked cars, awnings, fire-escape landings and naturally shaped branches. Each must have a real-life purpose, reachable landing and believable scale; only include objects/mechanics appropriate to the approved level. Background geometry is not a platform unless the level data says so.
- Make interior/exterior windows passable both ways where planned. Use visible physical barriers, small recoverable falls, safe rest points, no long empty runs and one or two harmless reactions. Use the existing jump limits/checker. Knock-offs need believable resting places and true falling animation. The open glowing box remains the end goal.
- Keep red and cream stripes exclusive to bounce cloth. U05's striped awning is inspiration for construction only; do not reproduce its stripe scheme on scenery.
- Plan decorative foreground, playable plane and distant backdrop together. Never conceal a required surface, route or cat with a tree, sign, building edge or lighting effect. Avoid adding unapproved lanes, fake markers or mechanics.

## Handoff and review

For a new design, record reference IDs and intended lessons in the level-design issue or local task record; include the approved plan, layout refs and mood. Show distinct layout options, get owner approval, block out, run route and browser checks, obtain layout approval before painting. For a paint pass, use the approved project-owned baseline and [art review gate](art-review-checklist.md), including native and assembled gameplay views, all applicable tests, lighting and masks. Inspiration does not substitute for gameplay, revision or style-baseline approval.

When adding more inspiration, give each a stable ID and record original source, rights status, visual lesson, constraints and candidate use; verify whether it can be shared before publishing. Do not change or duplicate gameplay assets just to add inspiration. Keep this guide the common reference for both Claude and ChatGPT.
