# University Park · Sources and credits

[Explore the model](Library/Walk.html) · [Project overview](../README.md) · [Contribute photographs](../CONTRIBUTING.md)

The model combines measurements and observations from different years. A footprint can establish the width of a wing, while a photograph can show how far the entrance sits behind the columns. Hidden walls, roof fittings and many interiors remain estimates.

## Campus and neighborhood

| Source | How it informed the model |
| --- | --- |
| Penn State Office of Physical Plant (OPP) through PASDA · [Building footprints](https://www.pasda.psu.edu/uci/DataSummary.aspx?dataset=5001) and [campus layers](https://mapservices.pasda.psu.edu/server/rest/services/pasda/PSU_Campus/MapServer) | Building outlines, paths, paving, parking, landscaping and crossings. Roof outlines sometimes extend over walkways. |
| [USGS 3D Elevation Program](https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer) | Ground elevations sampled on a 9 m grid. The model adjusts individual paths and landings to meet doorways. |
| Woolpert for T3GS and Penn State · [April 2025 lidar survey](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=PSU_OPP_LIDAR2025.xml) | Selected laser returns help establish building heights, roof profiles and steps. The [Old Main measurement notes](Library/Source/lidar_notes.md) show how the clock tower was checked. |
| Penn State OPP and the Arboretum · [University Park tree inventory](https://www.arcgis.com/home/item.html?id=1fb758f9ccd04fa39d6b5ffde43639ac) | Tree positions and many canopy radii. Heights are approximate. Some woodland is generated. |
| Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) | Additional streets, paths, buildings, points of interest, land use and traffic directions in and around State College. |
| Centre Area Transportation Authority · [Transit data](https://catabus.com/developer-tools/) and [Blue Loop route](https://catabus.com/services-schedules/catabus/system-map/blue-loop-campus-route-schedule/) | The model fits the route to its road surfaces and traffic islands. It simulates travel times. |

## Old Main, Steidle and Lewis Katz

[Penn State’s evacuation diagrams](https://equity.psu.edu/staff/evacuation-maps/old-main.pdf) supplied ten views of five floors. They helped place adjoining rooms and stairs. Matching opposite sheet orientations left uncertain wall positions and heights. [The lighting project](https://sladenfeinstein.com/index.php/projects/details/pennsylvania-state-university), [Penn State’s account of the frescoes](https://www.psu.edu/news/campus-life/story/hidden-gems-land-grant-frescoes-old-main) and a [student tower tour](https://onwardstate.com/2022/04/28/photo-story-a-tour-of-old-mains-bell-tower/) helped identify fixtures, scenes and views. The game uses original illustrations. The tower shortcut is a modeling choice.

For Steidle and Lewis Katz the project used the OPP building outlines and 2025 survey listed above. Checking matching vertices revealed a coordinate offset of about 0.93 m between the two exports. The fit informs the game’s geometry. No new site measurements were taken.

## Reading the architecture

At Old Main, compare the [lawn view](https://commons.wikimedia.org/wiki/File:Old_Main_at_Pennsylvania_State_University_from_Old_Main_Lawn.jpeg), [terrace and portico](https://commons.wikimedia.org/wiki/File:Penn_state_old_main_summer.jpg) and [clock tower](https://commons.wikimedia.org/wiki/File:Penn_state_old_main_bell_tower.jpg) with the [restoration team's measurements](https://www.masonrypreservation.com/project/restoring-a-treasured-university-landmark-for-generations-to-come/). Penn State also documents the [armillary sphere](https://www.psu.edu/news/campus-life/story/old-main-beginnings-penn-state) and the [1871 bell](https://www.psu.edu/news/story/old-main-bell-penn-state).

The screenshots in this project show the model. The reference photographs belong to their respective creators. Follow each source link for the photographer's credit and terms.

## Reuse and attribution

- The [MIT license](Source/LICENSE) covers the bundled Three.js library. Keep its copyright and permission notice with copies of the library.
- The OpenStreetMap-derived map data in [campus.json](Source/campus.json) is available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Retain the OpenStreetMap attribution.
- Each provider's terms apply to its own material. Some records, including the tree inventory, lack an explicit reuse license in the metadata we reviewed. Check the provider's current terms before redistributing those data. No single license covers the whole project.

## Interiors and Curtin Road

The [illustrated research notes](Research/Campus-Reconstruction.pdf) list records, publications and product references on pages 41–45. [Location notes](Interiors.md) describe the reconstructions and their gaps. Campus records, the public Immersive Lab tour, library archives, public photographs and manufacturers’ drawings informed the geometry. Some additional details came from visitor photos shared for this project. The working photo collection and its metadata stay outside the repository.

The badge in the public Creamery model is original project artwork. BUNN and other product names identify references. A candidate product does not establish which model Penn State purchased. This independent work has no university or manufacturer endorsement.
