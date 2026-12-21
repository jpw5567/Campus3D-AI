# Old Main in four seasons

*Campus3D-AI · Penn State University Park · Release notes*

I miss the shade on the walk from downtown State College to Pattee and Paterno Libraries. How much of that walk could I bring back?

For now, I’m focusing on campus exteriors. This release is a more detailed model of Old Main and its lawn, from the bus stop on College Avenue to the roof above the front columns. You can walk from the gates to the plaza, change the season and see how the light moves. I’ll return to interiors as better photos and plans become available.

[**Download the game**](https://github.com/jpw5567/Campus3D-AI/releases/download/v0.4.0/Old-Main-Lawn.html) · [**Read the illustrated release notes**](Old-Main-Lawn-Release-Notes.pdf) · [Explore the full campus](../README.md)

| Spring | Summer | Autumn | Winter |
| --- | --- | --- | --- |
| ![Old Main in spring](images/spring.jpg) | ![Old Main in summer](images/summer.jpg) | ![Old Main in autumn](images/autumn.jpg) | ![Old Main in winter](images/winter.jpg) |

Open **Old-Main-Lawn.html** in desktop Edge or Chrome. Drag to look around, use **WASD** to walk and press **Space** twice to double jump. The doors stay closed in this exterior scene. The previous [campus walk](https://github.com/jpw5567/Campus3D-AI/releases/download/v0.3.0/Walk.html) includes the interiors.

### Campus now

I’m experimenting with a way to see what campus might look like right now. Click Campus now to try it. The model uses local time and a weather report from [Open-Meteo](https://open-meteo.com/) to set the light, clouds, wind and precipitation. The request can fail, and conditions on the lawn may differ. Manual controls work offline.

## What GPT could work out

GPT compared two stretches down the middle of the lawn. The campus elevation grid gives a drop of about 2.6 m over the first 80 m and 5.9 m over the next 80 m. The lower stretch is more than twice as steep.

GPT aligned the campus map with the 2025 laser survey (LiDAR) to estimate the pitch of the roof above the front columns. Over 5.85 m toward the lawn, the roof drops about 88 cm. GPT then modeled the sloping roof, the flat deck behind the stone wall and the lights as separate pieces. The light spacing is still an estimate.

## The stairs GPT missed

I kept finding errors after GPT had checked its own work several times. On the west walk beyond the plaza, my character could walk smoothly from one level to the next. GPT had turned a flight of stairs into a slope.

The laser scan showed a drop of about 45 cm. We couldn’t make out the individual steps from that measurement. Penn State’s campus map marked a staircase at the junction, so GPT modeled three steps about 15 cm high. A side view would help us check that estimate.

Most of the walking tours and vlogs I found showed only a small part of campus. Sometimes I took over the laptop, played a video and asked GPT to watch with me. I’d pause and ask, “What did you learn?” At the plaza, we could follow a railing to its end and see where the landing met the grass. Farther down the path, we needed the map again.

### Counting windows from a floor plan

GPT put five windows in each row along the east side of the rear wing. The evacuation plans and a garden photograph showed six. The roof above has five dormers. Tracing the outline on each floor also helped us locate the corners.

When the camera never turns the corner and the plan leaves it blank, GPT has very little to go on. A convincing guess can survive several rounds of review.

## The walk I remember

I can’t quite put my finger on it, but I remember the trees being much taller. We’re still working on how the branches spread and how much shade reaches the walk.

We modeled all 402 trees listed for this area in Penn State’s 2023 inventory. GPT estimated 168 heights from laser data and the other 234 from the type of tree and the width of its crown.

GPT missed a lot of plants, especially shrubs and ground cover. The roads still look rough, too. The pavement looks chipped along many edges, and patches of grass show through.

## What helps us rebuild a scene

A wide shot places a path beside a building. A second angle shows how it turns the corner. A known distance gives us scale. At Old Main, I’d especially like a side view of the west steps with both landings, and a short walk along the curb by the College Avenue bus stop.

## Help improve Old Main

- **Spot a mistake?** One photo showing what’s there now is enough. A short video walking through the spot is welcome, too. Tell me where you stood and which way you were facing.

- **Want more detail?** Send a close-up of the real thing. A photo of where a railing ends or how grass meets a curb can change how we model the entire walk.

- **Know the plants?** A photo with the tree, shrub or flower identified would be especially helpful. For shade, include the path and the approximate time of day.

- **Seen a floor plan?** A publicly posted restroom guide or fire evacuation map can help us trace the building’s outline, corners and window spacing. If photography is allowed, include the floor label and the whole outline.

Advice and memories are welcome, even without a photo. GitHub submissions are public. Please share only material you have permission to post and leave out people and private details.

[Share a photo or short video](https://github.com/jpw5567/Campus3D-AI/issues/new?template=campus-photo.yml) · [Send a correction or suggestion](https://github.com/jpw5567/Campus3D-AI/issues/new?template=map-correction.yml)

## Selected sources

[2025 laser survey](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=PSU_OPP_LIDAR2025.xml) · [Walks and stairs](https://mapservices.pasda.psu.edu/server/rest/services/pasda/PSU_Campus/MapServer/7) · [Evacuation plans](https://equity.psu.edu/staff/evacuation-maps/old-main.pdf) · [Garden photo](https://onwardstate.com/2025/05/07/photo-story-a-photographic-time-capsule-of-penn-state-in-may-of-2025/) · [Walking tour](https://www.youtube.com/watch?v=R81NaRZISTU&t=253s) · [Tree inventory](https://www.arcgis.com/home/item.html?id=1fb758f9ccd04fa39d6b5ffde43639ac)
