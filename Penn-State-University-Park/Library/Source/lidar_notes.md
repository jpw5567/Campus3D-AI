# Measuring Old Main from the 2025 campus survey

These measurements guide the editable model. They are estimates from a sample of airborne laser returns, with no survey claim for a particular molding, flag or finial. The numbers below record the measurements independently of any artistic adjustments.

## Reproduce the check

Run `python lidar_check.py --profiles` in this folder with NumPy installed and internet access. The program reads about 28 MB of selected byte ranges into memory. To use an existing LAS copy offline, run `python lidar_check.py 230019350.las --profiles`. No lidar files are required by the game.

The [Penn State Office of Physical Plant metadata](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=PSU_OPP_LIDAR2025.xml) identifies the April 2025 University Park flight, coverage and units. Credit goes to Woolpert for the T3GS/Penn State University 0.5 m lidar survey. The script samples eight overlapping strips from the original [230019350.las tile](https://www.pasda.psu.edu/download/psu_opp/2025Orthophotos/LIDAR/ClassifiedTiles/230019350.las) hosted by PASDA. The full file is approximately 689 MB. Sample selection uses point record offsets in this edition of the tile. A new edition may need different offsets.

The horizontal system is NAD83(2011) Pennsylvania State Plane North. The vertical datum is NAVD88. All LAS axes use US survey feet, converted with 1200/3937 metres per foot. The reference plane for the game is the pavement at the bottom of the central stairs, sampled at a median elevation of 1168.12 ft. The lawn slopes, so measuring from a distant camera or the flagpoles gives a different height.

The [campus building footprint](https://mapservices.pasda.psu.edu/server/rest/services/pasda/PSU_Campus/MapServer/1), Old Main object 318, spans about 72.0 m along the facade and 43.75 m from the rear projection to the front portico. Each end wing is roughly 11.6 m wide. The central portico is 23.43 m across and projects 6.15 m past the recessed front wall. In the script, x runs along the facade from the observed tower centerline. Distance b is measured towards the lawn from the line connecting the rear outer corners of the two end wings. The tower is near b = 17.01 m. The stair run extends approximately from b = 34.5 to 40.0 m. The b coordinate has a different origin from the model's Y axis.

## Observed heights

The check retained 285,643 nearby returns. The tables below use medians of selected patches or the stated local extrema. Decimal places preserve the calculation for comparison. Uncertainty in identifying edges and attaching labels to partial returns is larger than the rounding.

| Feature | Elevation in US survey ft | Height above stair approach in m |
|---|---:|---:|
| Central approach | 1168.12 | 0.00 |
| Terrace behind steps | 1175.75 | 2.32 |
| Outer projecting trim along the recessed wall and east wing | about 1216.0 | 14.60 |
| Sloped roof near front wall line | 1218.6–1218.8 | 15.39–15.45 |
| Projecting portico cornice | 1218.72 | 15.42 |
| Higher portico surface behind cornice at b = 30.5 m | 1226.62 | 17.83 |
| Main roof ridge | 1233.28 | 19.86 |
| Lower tower landing | 1239.30 | 21.70 |
| Parapet around lower landing | 1243.06 | 22.84 |
| Ledge above clock stage | 1259.40 | 27.82 |
| Base transition at open belfry | 1265–1266 | 29.53–29.83 |
| Top rim of belfry below dome | 1291.25 | 37.53 |
| Narrow dome neck | 1302.93 | 41.09 |
| Lip near lantern base, sparse sample | 1305–1306 | 41.72–42.03 |
| Upper lantern ledge | 1312.46 | 43.99 |
| Last sample in taper below gap | 1316.53 | 45.24 |
| Highest sampled point | 1319.16 | 46.04 |

The tapered cap narrows to a return about 0.30 m from the axis at 1316.53 ft. Four returns just above it cluster within 0.24 m of the centerline at 1318.28–1319.16 ft. They could be hardware at the top. The scan cannot identify a lightning rod or rule out thinner features above the highest return. The contractor, [Masonry Preservation Services](https://www.masonrypreservation.com/project/restoring-a-treasured-university-landmark-for-generations-to-come/), reports a 79 ft rise from the lower landing to the lantern top. Starting at the observed lower landing gives about 45.78 m above the approach, within the range of the narrow upper returns. The [Penn State restoration report](https://www.psu.edu/news/campus-life/story/old-main-bell-tower-undergo-restoration-extend-life-iconic-landmark) dates this tower to 1930.

Thin decoration, hidden surfaces and vertical faces between ledges have much sparser returns. The script's profile mode prints the height bands and radial spread for checking those interpretations. Reported survey accuracy over open ground does not imply equivalent accuracy on roof edges.
