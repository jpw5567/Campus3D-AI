# University of Iowa · Iowa City campus walks

## Download and start

[**Download Iowa-Explorer.zip (130 MB)**](https://github.com/jpw5567/Campus3D-AI/releases/download/iowa-v0.1.0/Iowa-Explorer.zip)

You only need this one ZIP. It includes all seven areas, the 3D viewer and the map. If you’re on GitHub’s release page, expand **Assets** and select **Iowa-Explorer.zip**. Both **Source code** downloads and **Code → Download ZIP** omit the playable package.

1. **Unpack the download.** On Windows, right-click `Iowa-Explorer.zip`, choose **Extract All…**, then **Extract**. On macOS, double-click the ZIP in Finder. Allow about 310 MB of free space if you keep both copies.
2. **Open the extracted folder.** Find `index.html` alongside `walk.html`, `assets` and `previews`. Windows may show the file simply as **index** if extensions are hidden. Keep all these items together.
3. **Open `index.html`** in a recent desktop version of Edge or Chrome. If it opens as text, right-click the file and choose **Open with**. Once extracted, the walk runs offline without installing anything.
4. **Choose A3 · Old Capitol** on the map, then click **Enter walk**. The map opens first so the browser can load just the area you choose. The size beside the button estimates what the viewer reads from your folder. There is no second download.
5. **Walk with WASD** and drag to look around. Press **M** to return to the map. At a walk boundary, select the neighboring area to continue.

![The seven areas on the Iowa City map with Old Capitol selected and the Enter walk button on the right](map.jpg)

## Choose a starting point

| Square | Start | Nearby |
| --- | --- | --- |
| A3 | Old Capitol | East lawn, MacLean and Schaeffer halls |
| A2 | Jessup and Macbride | North lawn and Jessup’s east steps |
| A1 | Cleary Walkway | Pappajohn and Chemistry |
| B1 | Clinton Street | Market Street and the north campus approach |
| B2 | Jefferson Street | Biology Building and Dubuque Street |
| B3 | Iowa Avenue | Downtown crossing at Dubuque |
| C3 | Linn Street | Storefronts and the alley south of Iowa Avenue |

## Controls

| Action | Control |
| --- | --- |
| Move and run | W A S D and Shift |
| Look around | Drag or use the arrow keys |
| Jump or double jump | Space once or twice |
| Fly or land | F |
| Rise or descend in flight | E or Q |
| Previous or next viewpoint | [ or ] |
| Return to this walk’s start | R |
| Choose another square | Map or M |
| Hide the controls | H |

Use the controls below the scene to change the season, time and weather. On touch screens, use the movement stick and drag to look around.

## If the walk doesn’t open

- **I see a folder called Campus3D-AI-main or Penn State files.** You have the repository source. Use the [Iowa Explorer download](https://github.com/jpw5567/Campus3D-AI/releases/download/iowa-v0.1.0/Iowa-Explorer.zip) instead.
- **The map opens but the scene is blank.** Check that you opened `index.html` from the extracted folder. If you moved a single HTML file or opened it inside the ZIP, extract the whole ZIP again. The viewer needs WebGL 2 and browser support for gzip decompression.
- **The scene takes a while or movement is uneven.** Wait for the area to finish loading. Try a smaller browser window, close other 3D tabs and check that hardware acceleration is on. **C3 · Linn Street** is a lighter starting point. **A1 · Cleary Walkway** can be demanding around the planting beds.
- **I’m stuck or lost.** Press **R** to return to the starting view or **M** to choose another walk.

This is an independent project. The University of Iowa has not endorsed this reconstruction.

## Scope and sources

This is an independent reconstruction. The square grid groups the walks by location. Walking limits follow the available model and can stop short of the square edge. Nearby geometry extends beyond those limits for context. Switch areas using the map. Buildings, trees, paving and paths are approximate, especially in the distance. Some downtown walls use plain finishes in place of artwork. The preview images are renders of the model.

The project uses [University of Iowa Facilities Management](https://maps.facilities.uiowa.edu/arcgis/rest/services/Base/BaseMapNoLabels/MapServer) building, walkway, stair and tree records, [Iowa City GIS](https://maps.iowa-city.org/server/rest/services/GeneralData/IowaCity_Buildings_ONLY/MapServer/0) footprints and [USGS Eastern Iowa LiDAR](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/LPC/Projects/IA_EasternIA_2019_B19/IA_Eastern_1_2019/LAZ/). Background mapping includes data from [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). Walking footage informed the geometry. The download excludes source videos, survey point clouds and private comparison pages.

The browser viewer includes Three.js. Its MIT license is included in `walk.html`.
