# What did GPT’s self-tests miss?

[Open the study](Campus-Reconstruction.pdf) · [View the run results](../Library/checks/OldMain.json) · [Run the tests](../BUILD.md#old-main-self-tests) · [Reuse the checklist](AI-Reconstruction-Checklist.md)

**The stairs worked. The entrance still looked wrong.** Try the walk at `#om018`. Go through the door toward the lawn, turn right and follow the handrail. When you reach the path, turn around.

| Climbing out | Looking back from the path |
| --- | --- |
| ![In-game view from inside the stair by 018](../Library/checks/OldMain018-inside.jpg) | ![The white enclosure and slab extend beyond the stone terrace in the model](../Library/checks/OldMain018-outside.jpg) |

## Why both versions passed

1. **A wall at the top.** GPT treated a zigzag on the [basement drawing](https://equity.psu.edu/staff/evacuation-maps/old-main.pdf) as the end of the stair. The simulated visitor turned back about 0.6 m before the wall. All six trips passed. The User found the dead end.
2. **A path outside.** GPT moved the stair under the terrace and extended the test onto the path. The visitor could now get out and back at two speeds, three frame rates and three positions across the flight. All 18 round trips passed.
3. **The view from outside.** The User spotted a white enclosure projecting through the exterior. GPT had already saved a picture showing it. White marks a missing finish. A slab sticking out over the pavement is a separate error. See pages 38–39 of the study.

## What the new test measures

**Open finding, v0.3.0.** The [self-test](../Library/Source/OldMainSelfTest.cjs) reads the two meshes embedded in the downloadable walk. At the center of the stair, the slab reaches **374 mm beyond the west edge of the terrace deck**. This is a distance in the game. The correct shape of the real entrance remains unknown.

The test now saves both views above. In strict mode it reports a failure while the slab projects beyond the deck by more than 1 mm. That tolerance catches this particular geometry error. Even a flush edge needs another visual check against a reference.

| Check | What passed in this build | What it can miss |
| --- | --- | --- |
| [Campus entries](../Library/EntryCheck.json) | 10 routes out and back, plus 13 handrail landings | Older tests expected a jump between scenes. The updated checks follow a visitor through the opening. |
| Stair beside 201 and the two wing stairs | 18 round trips including the turns into the flights | A landing can still look wrong from underneath. |
| Doors on floors 1 and 2 | 732 simulated round trips at 122 openings | A door absent from the model is absent from this loop too. |
| Doors in the basement and on floors 3 and 4 | 483 round trips at 161 openings | A missing opening and an extra one can leave the total unchanged. |
| Fourth-floor partitions | Checks beside 404 and 416 and a solid wall between 417 and 419 | The recorded positions are regression checks against the reviewed model. Actual widths and swings remain estimates. |
| Map | Seven label and marker checks, including the landing and tower deck | Both the map and walk use the same geometry. |
| Roof, ceilings and tower shortcut | 63 checks in the model | The actual last turns to the tower are still unknown. |

## Before calling a fix complete

- [ ] Start one room earlier. Turn into the route, cross the threshold and continue past the original failure.
- [ ] Try the wall beside the opening. A doorway can work even if the entire wall also lets a visitor through.
- [ ] Look back from outside, from each side and from below. Compare the sill, cladding and pavement in the same frame.
- [ ] Check a source independent of the model. Trace the neighboring room on the original plan or find a second photograph.
- [ ] Record what GPT detected, what someone else noticed and what remains unresolved. Keep an example that fails on the old build.

These checks exercise a reconstruction. They cannot establish real evacuation routes, public access or code compliance.
