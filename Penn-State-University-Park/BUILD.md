# Building University Park

[Campus overview](README.md) · [Sources and credits](Notes.md) · [Blender files](Blender/README.md)

To explore the campus, download [Library/Walk.html](Library/Walk.html) and open it locally in a recent browser with WebGL. The map runs offline. The remaining instructions are for editing or rebuilding it.

## Rebuild the browser map

Start in `Penn-State-University-Park`. Run the commands below in the same terminal. Use Python 3.10 or newer. In a virtual environment, install the numerical and geometry libraries used by the generators.

```sh
cd Library/Source
python -m pip install numpy scipy shapely
python game.py
python Verify.py
```

`game.py` combines the shared engine and terrain in [Source](Source/) with the building meshes, lighting and controls in [Library/Source](Library/Source/). Keep these folders in place. The build replaces `../Walk.html`. Reload the local file to see the result. `Verify.py` checks saved geometry, including the join between Old Main’s halves.

## Change a building

Run the relevant generator after editing the Python files. Each writes new geometry beside the script. Then rerun `python game.py` and `python Verify.py`. For changes to JavaScript or CSS, the two build commands above are sufficient.

| Area | Generator | Optional shading script |
| --- | --- | --- |
| Old Main, steps, hardware and armillary sphere | `python kit.py` | `bounce.py` |
| Schwab Auditorium and memorial bench | `python schwab.py` | `schwab_bake.py` |
| Carnegie Building and surroundings | `python carnegie.py` | `carnegie_bake.py` |
| Fourteen other landmark groups, including the libraries, Steidle and Lewis Katz | `python mall.py` | `mall_bake.py` |

The plaza uses the supplied `court.json`. For the twelve groups in `mall.py`, update the building module’s saved views, collision shapes, rails and test routes when moving an entrance. Check the generated JSON changes before committing.

For soft shadows in recesses, run the matching shading script in Blender after regenerating geometry and before building the HTML. Mesh hashes prevent old shading from being applied to changed geometry. The command below uses Blender 4.5.18 on the executable path.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P mall_bake.py
```

## Test walking and jumping

Install Playwright locally with Node.js and npm. The browser checks and scene export both use headless Chromium. If you already have Playwright, use its Chromium installation or set `EDGE_PATH` to a compatible executable.

```sh
npm install --no-save --no-package-lock playwright
npx playwright install chromium
node review.cjs test
```

The six checks exercise selected routes, entries, landings and railings. They replace the JSON reports in `Library/`. Inspect any nonempty error lists.

## Old Main self-tests

From `Library/Source`, use Node.js with Playwright and Chromium as above. Set `EDGE_PATH` to use Edge instead. The test runs offline against the compiled walk, writes [OldMain.json](Library/checks/OldMain.json) and saves two views of the stair by 018. Pass a separate output folder to keep the published report intact.

```sh
node OldMainSelfTest.cjs
node OldMainSelfTest.cjs ../Walk.html ../review-output --strict
```

**Expect a nonzero exit from the strict command in v0.3.0.** The slab by 018 still projects past the terrace. Normal mode checks movement, doors, map markers and roof behavior and records the independent exterior finding. Strict mode also fails on that projection. Inspect [the two views and the reason for the failure](Research/Self-tests.md) before changing the expected values.

To rebuild the hall after editing a `foyer_*.py` module, run `python foyer.py`, then `python game.py` and the tests above. The six illustrations in `Fresco/` ship with the source. To export new editable studies, use the commands below. They write to `Library/` and leave the published scenes in [Blender/Studies](Blender/Studies/) unchanged.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P foyer_blend.py
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P blend_pair.py
```

## Check the new rooms

From the same directory, run the following checks against the local Walk.html. Set EDGE_PATH to your Chromium-compatible browser executable. The first four commands test travel, room changes and collisions. The final two load the lab and check the outdoor objects. Run the Creamery test from a scratch directory if you want to keep a previous Creamery.json report.

```sh
node HUBCheck.cjs audit travel
node ReadingCheck.cjs audit
node StudyCheck.cjs audit
node CreameryCheck.cjs
node ReadingCheck.cjs lab
node OutdoorCheck.cjs
```

The checks exercise the model. They cannot verify a floor height or identify a furniture supplier. See [the location report](Interiors.md) for unresolved questions.

## Regenerate the Creamery and HUB assemblies

The ready-to-edit files are in [Blender/Interiors](Blender/Interiors/). To make a fresh export from the generators in Library/Source, use a new destination. Keep the two JSON files for context and view heights beside the Creamery geometry. The first command creates all four files.

```sh
python export_interiors.py NewInteriors
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P creamery_blender.py -- --source NewInteriors/creamery-model.json --output NewInteriors/Creamery
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P hub_blender.py -- --source NewInteriors/hub-model.json --output NewInteriors/HUB
```

## Export an editable campus scene

For the prepared scene, see [Blender/README.md](Blender/README.md). To export your changes, rebuild the HTML first. Use a fresh, empty export folder with ample disk space. Back up any edits to `Library/LibraryWalk.blend` because `scene.py` replaces that file.

```sh
node export.cjs ../../CampusExport
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../../Source/to_blender.py -- ../../CampusExport
blender -b --factory-startup --disable-autoexec ../../CampusExport/PennState.blend --python-exit-code 1 -P scene.py -- map
blender -b --factory-startup --disable-autoexec ../LibraryWalk.blend --python-exit-code 1 -P Verify.py
```

The last command reopens the finished scene and checks meshes, materials and cameras. The exporter runs in one direction. To keep the walk and Blender scene aligned, make shared changes in the generators and rebuild both outputs.
