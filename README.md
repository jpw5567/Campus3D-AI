# Campus3D-AI

[![Play Now — download the Penn State walk (32 MB)](.github/play-now.svg)](https://github.com/jpw5567/Campus3D-AI/releases/download/v0.2.0/Walk.html)

Open the downloaded **Walk.html** in Chrome or Edge on your computer. It runs offline, with no installation or Blender required.

**WASD** to walk · **Drag** to look around · **K** to drive a kart

[**Room shortcuts and screenshots**](Penn-State-University-Park/Interiors.md) · [**Read the illustrated study**](Penn-State-University-Park/Research/Campus-Reconstruction.pdf) · [**Download the PDF**](https://github.com/jpw5567/Campus3D-AI/releases/download/v0.2.0/Campus-Reconstruction.pdf)

I studied mathematics at Penn State. When I started this, I knew absolutely nothing about 3D modeling or game development. I just wanted to walk around my old campus again.

## How much can I explore today?

You start in front of Pattee Library. Head upstairs to the “Harry Potter Room,” or turn around and walk down Pattee Mall toward Old Main. Take a detour to Old Botany and try the doors. The hallway inside follows a floor plan from 1952.

| Inside the HUB | Berkey Creamery |
| --- | --- |
| ![The timber seating steps under the glass roof of the HUB’s east atrium](Penn-State-University-Park/Library/images/Wide.jpg) | ![The chilled display and stocked shelves inside Berkey Creamery](Penn-State-University-Park/Library/images/creamInside.jpg) |
| Start at the lawn entrance and follow the dining passage to the wooden steps in the east atrium. | Walk past the freezers and coffee counter, then go through the back doors to the patio. |

- **Pattee and Paterno Libraries.** Try the sliding glass door in West Pattee’s Immersive Lab. You can also visit the café in Paterno.
- **Student housing.** Look around an East Halls double and a two-bedroom Nittany Garden apartment. Both are example layouts.
- **Curtin Road.** Follow the sidewalk from the Creamery past East Halls to the Intramural Building. The walk ends at the front doors.

You can explore the grounds around [15 individually modeled landmarks](Penn-State-University-Park/PROGRESS.md). Most buildings across the wider map are still simple shells. [Jump straight to a room or a walking route](Penn-State-University-Park/Interiors.md).

## A little research project on the side

**How much of a real place can GPT reconstruct from public information it finds on its own?** I keep coming back to two small details on campus.

### The turtle in front of Old Main

Ever notice the little turtle holding up the sphere outside Old Main? In the photos I’d seen, parts of the rings were hidden. So how did GPT know what was written on the other side?

| The armillary sphere in the model | A closer look at the turtle |
| --- | --- |
| ![Reconstructed sphere with Roman numerals inside the wide band and zodiac signs outside](Penn-State-University-Park/Research/images/armillary.jpg) | ![The reconstructed bronze turtle supporting the rings](Penn-State-University-Park/Research/images/turtle.jpg) |

GPT found [Penn State’s account of the Class of 1966 gift](https://www.psu.edu/news/campus-life/story/old-main-beginnings-penn-state). It describes a turtle supporting seven rings. The clue to the markings was in [a photographer’s caption from 2017](https://photo.nullprogram.com/penn-state/psu04/). The widest ring has Roman numerals on the inside and signs of the zodiac on the outside. GPT still had to estimate the spacing.

### The chair that faced the wrong way

In West Pattee’s Immersive Lab, GPT had six [360° views](https://immersive.psu.edu/spaces/) to work with. The first time around, it got the blue chair backwards. When GPT turned it around, the little writing surface cut into the armrest.

| First attempt | After looking up the chair |
| --- | --- |
| ![Early reconstruction with the back of the blue chair facing the aisle](Penn-State-University-Park/Research/images/first-tablet.jpg) | ![Revised reconstruction with the seat facing the aisle and the writing surface beside the armrest](Penn-State-University-Park/Research/images/revised-tablet.jpg) |

I suggested we try to identify the chair first. GPT found a likely match, the **Steelcase i2i**. I pointed it back to [one product photo](https://images.steelcase.com/image/upload/c_fill,q_auto,f_auto,h_848,w_1140/v1435844496/www.steelcase.com/10-0000753.jpg) where you can see the metal link under the writing surface. [Steelcase’s guide](https://www.steelcase.com/content/uploads/2024/02/i2i-Spec-Guide.pdf#page=2) showed how it pivots in two places. GPT used both to rebuild the support.

That chair changed the way we worked. When we got to Pattee’s “Harry Potter Room,” we started with one table, eight chairs and two lamps. Once we knew how they fit together, we could build a whole room around that pattern.

I asked GPT to [tell the story in pictures](Penn-State-University-Park/Research/Campus-Reconstruction.pdf), including what it found on its own, where I stepped in and what we still got wrong. It’s an informal case study. We still need to test how much the new approach helps.

## Back to campus

My goal is to recreate **Penn State’s University Park campus and the surrounding neighborhoods of State College** in 3D, inside and out, right down to the weird little things that only someone who lived here would remember.

I want you to be able to revisit campus in **all four seasons**. Imagine spring rain on College Avenue, summer mist lifting off Old Main Lawn, autumn leaves swirling down Pattee Mall and that quiet walk home from the library as snow piles up along the sidewalks.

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

## Build a piece of Penn State

Each landmark has its own editable [Blender file](Penn-State-University-Park/Blender/README.md). You can start with [Old Main](Penn-State-University-Park/Blender/Buildings/Old-Main.blend) or pick a building you know better than I do. The [build guide](Penn-State-University-Park/BUILD.md) covers the code behind the walk and how to test your changes.

**A small confession** — I know absolutely nothing about Git. I’m figuring out GitHub and pretty much everything else as I go. If you need me to do anything on my end, please just let me know! If you can walk me through it step by step, I’d really appreciate it.

[Campus guide](Penn-State-University-Park/README.md) · [Data sources and credits](Penn-State-University-Park/Notes.md) · [Releases](https://github.com/jpw5567/Campus3D-AI/releases)

*An independent alumni project. Penn State has not endorsed this reconstruction. It is a work in progress and is unsuitable for navigation or accessibility planning.*

---

## One last thing…

My goal is to make a Mario Kart–style game set on campus.
