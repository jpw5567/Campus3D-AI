# Campus3D-AI

## A more detailed model of Old Main and its lawn

[**Download Old Main Lawn**](https://github.com/jpw5567/Campus3D-AI/releases/download/v0.4.0/Old-Main-Lawn.html) · [**Read the illustrated release notes**](Penn-State-University-Park/Old-Main-Lawn/Old-Main-Lawn-Release-Notes.pdf) · [How to help](Penn-State-University-Park/Old-Main-Lawn/README.md#help-improve-old-main)

I miss the shade on the walk from downtown State College to Pattee and Paterno Libraries. For now, I’m focusing on exteriors. I started with a more detailed version of Old Main and the walk up from College Avenue.

Look for the curved steps at the bus stop, follow the slope of the lawn to the plaza, then fly up to see the windows and the shallow roof above the columns. Explore the same view in **all four seasons** or try **Campus now**, an experimental weather simulation.

| Spring | Summer | Autumn | Winter |
| --- | --- | --- | --- |
| ![Old Main in spring](Penn-State-University-Park/Old-Main-Lawn/images/spring.jpg) | ![Old Main in summer](Penn-State-University-Park/Old-Main-Lawn/images/summer.jpg) | ![Old Main in autumn](Penn-State-University-Park/Old-Main-Lawn/images/autumn.jpg) | ![Old Main in winter](Penn-State-University-Park/Old-Main-Lawn/images/winter.jpg) |

Open **Old-Main-Lawn.html** in desktop Chrome or Edge. The scene runs offline except for the optional weather report. To go inside Old Main or explore the rest of campus, use the full walk below.

## The full campus walk

[![Play Now — download the Penn State walk (39 MB)](.github/play-now.svg)](https://github.com/jpw5567/Campus3D-AI/releases/download/v0.3.0/Walk.html)

Open the downloaded **Walk.html** in Chrome or Edge on your computer. It runs offline, with no installation or Blender required.

**WASD** to walk · **Drag** to look around · **M** for the floor map in Old Main · **K** to drive a kart outdoors

[**Explore the model**](#how-much-can-i-explore-today) · [**Room shortcuts**](Penn-State-University-Park/Interiors.md) · [**Read the illustrated study**](Penn-State-University-Park/Research/Campus-Reconstruction.pdf) · [**Download the PDF**](https://github.com/jpw5567/Campus3D-AI/releases/download/v0.3.0/Campus-Reconstruction.pdf)

I studied mathematics at Penn State. When I started this, I knew absolutely nothing about 3D modeling or game development. I just wanted to walk around my old campus again.

## Inside Old Main

I started with the view from the lawn. Now you can walk up the grand staircase, turn around on the landing and look back through the columns toward the front doors. Try **M** to see which floor you’re on.

| Grand stair hall | Second-floor gallery |
| --- | --- |
| ![The split stairs, portraits, chandelier and mural in Old Main](Penn-State-University-Park/Library/images/foyer.jpg) | ![Looking past the iron rail and columns toward the front entrance](Penn-State-University-Park/Library/images/omBalcony.jpg) |

[Explore the basement through the fourth floor](Penn-State-University-Park/Interiors.md#inside-old-main) or choose **Tower deck** for the view over campus. The white rooms are rough layouts based on evacuation maps. The last stretch to the tower is still a shortcut.

## A little research project on the side

**How much of a real place can GPT reconstruct from information it finds online?**

| The turtle outside Old Main | The blue chair in West Pattee |
| --- | --- |
| ![The bronze turtle supporting the armillary sphere in the model](Penn-State-University-Park/Research/images/turtle.jpg) | ![The reconstructed blue chair and its pivoting writing surface](Penn-State-University-Park/Research/images/revised-tablet.jpg) |
| GPT used plaza photos to estimate the turtle’s shape. [Penn State’s account of the sculpture](https://www.psu.edu/news/campus-life/story/old-main-beginnings-penn-state) and [a photographer’s caption](https://photo.nullprogram.com/penn-state/psu04/) helped it infer how the rings fit together and what markings were hidden from view. | GPT used the front view of the blue chair in the [lab tour](https://immersive.psu.edu/spaces/) to find a likely match, the **Steelcase i2i**. With [product photos](https://images.steelcase.com/image/upload/c_fill,q_auto,f_auto,h_848,w_1140/v1435844496/www.steelcase.com/10-0000753.jpg) and [Steelcase’s specifications](https://www.steelcase.com/content/uploads/2024/02/i2i-Spec-Guide.pdf), GPT could model the entire chair, including the back we couldn’t see in the tour. |

The [illustrated PDF](Penn-State-University-Park/Research/Campus-Reconstruction.pdf) is my attempt to figure out what GPT actually did. I kept asking it where it found the clues, how it pieced them together and where it had to guess. GPT wrote most of the report based on those conversations. It also covers the problems I ran into and the strategies I developed to tackle them.

**The biggest surprise was a staircase that passed two different walking tests.** The first time, the simulated visitor turned around just short of a blank wall. After GPT opened a way out, the visitor made 18 round trips. Then I looked back from the sidewalk. Part of the stair enclosure was sticking out of the building. GPT had already saved a picture showing the problem and missed it.

The [revised 45-page paper](Penn-State-University-Park/Research/README.md) follows the turtle on page 5, the chair on pages 8–10 and Old Main on pages 32–39. You can [see what GPT’s self-tests missed](Penn-State-University-Park/Research/Self-tests.md) or [try the checklist on another building](Penn-State-University-Park/Research/AI-Reconstruction-Checklist.pdf).

## Back to campus

My goal is to recreate **Penn State’s University Park campus and the surrounding neighborhoods of State College** in 3D, inside and out, right down to the weird little things that only someone who lived here would remember.

I’d love to extend **all four seasons** to the rest of campus. Imagine spring rain on College Avenue, summer mist lifting off Old Main Lawn, autumn leaves swirling down Pattee Mall and that quiet walk home from the library as snow piles up along the sidewalks.

**Want to build your own campus in 3D?** Students, alumni and staff from any university are welcome to join Campus3D-AI and lead the reconstruction of their own campus. Each university gets its own folder in this repository. [Tell us which campus you’d like to build](https://github.com/jpw5567/Campus3D-AI/issues/new?title=New%20campus%20idea).

[**Explore the campus**](Penn-State-University-Park/README.md) · [**See the original 15 landmarks**](Penn-State-University-Park/PROGRESS.md) · [**Share your photos**](https://github.com/jpw5567/Campus3D-AI/issues/new?template=campus-photo.yml) · [**Explore the Blender models**](Penn-State-University-Park/Blender/README.md)

![Old Main, its steps and the armillary sphere seen from the lawn in the 3D model](Penn-State-University-Park/Library/images/view9.jpg)

*Old Main in the model. Campus maps, laser scans and architectural drawings help establish the scale, slopes and layout. Photos fill in the details.*

## We need more photos. More videos. More compute!

**Walk through the HUB often?** I could use your help with [one stretch of the east atrium](Penn-State-University-Park/Interiors.md#the-hub-and-the-missing-connection). Does the floor slope down from the east doors to the wooden steps? A short video of that walk with the floor in view would help me check.

I’m also after the little things you remember years later that never make it into a campus tour.

For instance, I swear I remember a toilet sitting right in the middle of a room somewhere in South Halls. If my memory is right, I’m afraid we’re going to have to model that too.

| Can you help? | What would make a difference |
| --- | --- |
| [**Outside**](https://github.com/jpw5567/Campus3D-AI/issues/new?template=campus-photo.yml) | Walk around the building. Show us the back door, the weird staircase, the path you cut across in winter. A few overlapping photos are gold. |
| [**Inside**](https://github.com/jpw5567/Campus3D-AI/issues/new?template=campus-photo.yml) | Where photography is allowed, show us what you see when you walk in. Turn around and look back at the entrance. That second angle can connect a whole lobby to the street. |
| [**Campus videos and vlogs**](https://github.com/jpw5567/Campus3D-AI/issues/new?title=Campus%20video%20reference) | Send a public link and a timestamp. A continuous walk from the sidewalk through a doorway and up a flight of stairs can answer ten questions at once. |
| [**More computing power**](https://github.com/jpw5567/Campus3D-AI/issues/new?title=I%20can%20help%20with%20rendering%20or%20testing) | Have a GPU and some time? Help render a building from several angles, test shadows or see how much campus your machine can handle. Tell us what you’d like to try. |

**Please read the [photo guide](CONTRIBUTING.md) before uploading.** Original files with all their camera metadata are especially useful. Attachments are public and may reveal exact locations, times and device details. Only share material you have permission to post. Keep people, private spaces and sensitive information out of the frame.

## How much can I explore today?

You start in Old Main. Step out onto the lawn, follow Pattee Mall to the library and head upstairs to the “Harry Potter Room.” [Jump straight to a room or a walking route](Penn-State-University-Park/Interiors.md).

### New in v0.3.0

| Old Main · Wing chair under the horses | Old Main · Tower deck |
| --- | --- |
| ![The gallery chair and lamp beneath the horse mural](Penn-State-University-Park/Library/images/omWingback.jpg) | ![Looking across campus from the balustrade](Penn-State-University-Park/Library/images/omDeck.jpg) |
| **Steidle Building · Exterior** | **Lewis Katz Building · Exterior** |
| ![Steidle’s curved portico and front steps](Penn-State-University-Park/Library/images/view150.jpg) | ![The glass facade of Lewis Katz above the sloping lawn](Penn-State-University-Park/Library/images/view160.jpg) |

### Rooms and routes

| Pattee’s “Harry Potter Room” | West Pattee Immersive Lab |
| --- | --- |
| ![Green reading lamps and wooden tables beyond the lounge in central Pattee](Penn-State-University-Park/Library/images/public-reading.jpg) | ![The main aisle beside the glass doors in the Immersive Lab](Penn-State-University-Park/Library/images/public-main.jpg) |
| **Paterno Library café** | **HUB east atrium · Work in progress** |
| ![Stools along the café counter in Paterno Library](Penn-State-University-Park/Library/images/study-cafeBar.jpg) | ![Timber seating between the two stairways under the glazed roof](Penn-State-University-Park/Library/images/Wide.jpg) |
| **East Halls double** | **Nittany Garden apartment** |
| ![Beds, desks and wardrobes in an example double room](Penn-State-University-Park/Library/images/study-eastDouble.jpg) | ![The living area in a sample two-bedroom apartment](Penn-State-University-Park/Library/images/study-garden.jpg) |
| **Berkey Creamery** | **Creamery patio** |
| ![The refrigerated island and display racks inside the Creamery](Penn-State-University-Park/Library/images/creamInside.jpg) | ![Blue umbrellas and outdoor tables on the brick patio](Penn-State-University-Park/Library/images/creamPatio.jpg) |
| **Curtin Road past East Halls** | **Intramural Building entrance** |
| ![The tree-lined sidewalk along Curtin Road beside the brick residence halls](Penn-State-University-Park/Library/images/creamRoute23.jpg) | ![The steps, planters and canopy at the end of the Curtin Road walk](Penn-State-University-Park/Library/images/creamIM.jpg) |

**The HUB is still a work in progress.** You can walk between the two stair halls, but we still need to check [the turns and floor levels near the east entrance](Penn-State-University-Park/Interiors.md#the-hub-and-the-missing-connection). The two housing interiors are sample layouts. The Curtin Road walk ends outside the Intramural Building.

### The original 15 landmarks

Most of these buildings have detailed exteriors. Try the doors at Old Botany to see a hallway modeled from a 1952 floor plan.

| Old Main | Pattee and Paterno Libraries | Schwab Auditorium |
| --- | --- | --- |
| ![A kart on the lawn facing Old Main](Penn-State-University-Park/Library/images/Old-Main-Kart.jpg) | ![The library steps and carved stone panels at the head of Pattee Mall](Penn-State-University-Park/Library/images/view111.jpg) | ![Schwab’s three arched doorways and front steps](Penn-State-University-Park/Library/images/view0.jpg) |
| **Old Botany** | **Carnegie Building** | **Sparks Building** |
| ![Old Botany’s brick façade and arched entrance](Penn-State-University-Park/Library/images/view30.jpg) | ![The approach to Carnegie’s raised entrance](Penn-State-University-Park/Library/images/view20.jpg) | ![The long walk to the terrace at Sparks](Penn-State-University-Park/Library/images/view40.jpg) |
| **Burrowes Building** | **McAllister Building** | **Henderson Building** |
| ![The central steps and windows of Burrowes](Penn-State-University-Park/Library/images/view50.jpg) | ![McAllister’s twin stairways and central landing](Penn-State-University-Park/Library/images/view60.jpg) | ![Henderson’s stone portico framed by brick wings](Penn-State-University-Park/Library/images/view70.jpg) |
| **Willard Building** | **HUB–Robeson Center · Work in progress** | **Biobehavioral Health** |
| ![The Willard Steps and entrance](Penn-State-University-Park/Library/images/view90.jpg) | ![The HUB seen from the lawn terrace](Penn-State-University-Park/Library/images/view80.jpg) | ![The limestone entrance of Biobehavioral Health](Penn-State-University-Park/Library/images/view120.jpg) |
| **Chandlee Laboratory** | **Davey Laboratory** | **Pond Laboratory** |
| ![Chandlee Laboratory at the corner facing Pollock Road](Penn-State-University-Park/Library/images/view100.jpg) | ![The observatory domes above Davey Laboratory](Penn-State-University-Park/Library/images/view130.jpg) | ![Pond Laboratory viewed across the lawn](Penn-State-University-Park/Library/images/view140.jpg) |

[**See what’s built and what’s missing at each landmark**](Penn-State-University-Park/PROGRESS.md) · [**Tell me what I got wrong**](https://github.com/jpw5567/Campus3D-AI/issues/new?template=map-correction.yml)

## Build a piece of Penn State

Each landmark has its own editable [Blender file](Penn-State-University-Park/Blender/README.md). You can start with [Old Main’s stair hall](Penn-State-University-Park/Blender/Studies/OldMain-Foyer.blend) or pick a building you know better than I do. The [build guide](Penn-State-University-Park/BUILD.md) covers the code behind the walk and how to test your changes.

**A small confession** — I know absolutely nothing about Git. I’m figuring out GitHub and pretty much everything else as I go. If you need me to do anything on my end, please just let me know! If you can walk me through it step by step, I’d really appreciate it.

[Campus guide](Penn-State-University-Park/README.md) · [Data sources and credits](Penn-State-University-Park/Notes.md) · [Releases](https://github.com/jpw5567/Campus3D-AI/releases)

*An independent alumni project. Penn State has not endorsed this reconstruction. It is a work in progress and is unsuitable for navigation or accessibility planning.*

---

## One last thing…

My goal is to make a Mario Kart–style game set on campus.
