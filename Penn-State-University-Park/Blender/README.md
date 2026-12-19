# Edit one building or open the whole campus

## New in v0.3.0

[Old Main’s hall and floor studies](Studies/OldMain-Foyer.blend), [Steidle](Studies/Steidle.blend) and [Lewis Katz](Studies/Lewis-Katz.blend) are independent scenes. [Download all three](https://github.com/jpw5567/Campus3D-AI/releases/download/v0.3.0/University-Park-Studies.zip) or pick one. The original linked campus below predates these studies. Use the [offline walk](../Library/Walk.html) to explore them together.

## Earlier interiors

[Download the 27 Blender files together](https://github.com/jpw5567/Campus3D-AI/releases/download/v0.2.0/University-Park-Interiors.zip) or [browse by location](Interiors/). The shop and the HUB each have a linked assembly. The library and housing studies open individually. These are separate editing scenes. The walk combines the locations in one browser file.

## Original campus and landmarks

The first release has **15 independent landmark files**. Each includes its own meshes, materials and camera views. The master scenes reference the architecture through relative links. These files were built and tested in Blender 4.5 LTS.

| I want to… | Open this |
| --- | --- |
| See how the clock tower and plaza were built | [Buildings/Old-Main.blend](Buildings/Old-Main.blend) |
| Study another building | Pick one file from [Buildings](Buildings/). A single file works on its own. |
| Compare the 15 landmarks in their campus positions | [Landmarks.blend](Landmarks.blend) with the entire Buildings folder beside it |
| See the streets, trees, surrounding buildings and terrain as well | Extract the complete **University-Park-Blender.zip** from [Releases](https://github.com/jpw5567/Campus3D-AI/releases/tag/v0.1.0) and open **University-Park.blend** inside it. |
| Walk around without Blender | Download [Walk.html](../Library/Walk.html) and open the saved file in a browser. |

Landmarks.blend leaves the space between buildings open on purpose. The full site accounts for most of the file size. Both masters use the same building files.

## Edit a landmark

1. Open its own file under Buildings. Use the Outliner to select the object or group. Use **Numpad 0** for the active camera or **Home** to frame all objects. The models already occupy their campus positions.
2. Preserve the named top-level collection, its parent axis and the relative position of the building. Save a working copy before a major edit.
3. Reopen Landmarks.blend or University-Park.blend to see the change. If Blender reports missing links, check that Buildings sits next to the master and the filenames still match [manifest.json](manifest.json).
4. To connect the optional full site to a repository checkout, copy only **University-Park.blend** from the release into this directory. Leave the checkout’s Buildings folder in place.

The lamps and cameras in a building file help inspect it separately. Changing a Blender file updates linked assemblies on reload. The browser walk has its own generated geometry. For changes that should also appear in the walk, follow [the build instructions](../BUILD.md).

## Check a set

Run this from the Blender directory. The checker reopens every file, counts geometry and cameras and resolves each link. It also checks the full campus when that optional file is present.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P check.py -- .
```

The manifest records the baseline model. Geometry edits can intentionally change the counts. Review unexpected differences before updating the baseline.

## Build a fresh set

Use the self-contained LibraryWalk.blend produced by [scene.py](../Library/Source/scene.py) and an empty destination. The split operation exports new files. If a collaborator has edited a building directly in Blender, reconcile that work before replacing any files.

```sh
blender -b --factory-startup --disable-autoexec ../Library/LibraryWalk.blend --python-exit-code 1 -P split.py -- ../NewSplit
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P check.py -- ../NewSplit
```

The split keeps the linked architecture and its camera views. The extra Old Main presentation scene remains in the original self-contained export. See the [data and model credits](../Notes.md).
