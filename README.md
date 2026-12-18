# Campus3D-AI

[![Play Now — download the Penn State walk (32 MB)](.github/play-now.svg)](https://github.com/jpw5567/Campus3D-AI/releases/download/v0.2.0/Walk.html)

Open the downloaded **Walk.html** in Chrome or Edge on your computer. It runs offline, with no installation or Blender required.

**WASD** to walk · **Drag** to look around · **K** to drive a kart

[**What’s new in University Park**](Penn-State-University-Park/Interiors.md) · [**Read the illustrated study**](Penn-State-University-Park/Research/Campus-Reconstruction.pdf) · [**Download the PDF**](https://github.com/jpw5567/Campus3D-AI/releases/download/v0.2.0/Campus-Reconstruction.pdf)

I studied mathematics at Penn State. When I started this, I knew absolutely nothing about 3D modeling or game development. I just wanted to walk around my old campus again.

## A little research project on the side

Somehow I went from missing Penn State to asking GPT why the coffee taps at the Creamery looked wrong.

That got me curious. **If I give GPT a place and a few clues, how much can it figure out on its own from public information?** At Pattee, a few photos and an old floor plan helped it put the green lamps back in the “Harry Potter Room.” At the Creamery, I pointed out the triangular shape by the tap. GPT found a top view of the hardware that showed how the guard bends around the handle.

| Pattee’s reading room | The coffee station at Berkey Creamery |
| --- | --- |
| ![Rows of green lamps and wooden reading tables in the model](Penn-State-University-Park/Library/images/public-reading.jpg) | ![The row of paired brewers and taps in the model](Penn-State-University-Park/Library/images/creamBrewers.jpg) |

I asked GPT to [write up what it did](Penn-State-University-Park/Research/Campus-Reconstruction.pdf), including my corrections and the things we still can’t explain. It’s an informal case study. We haven’t tested yet how much this approach improves accuracy.

**Know the HUB?** You can walk between the two stair halls now, but my estimates for the east entrance and the atrium floor disagree by **0.90 m**. A short clip from the east doors to the wooden steps with the floor in view would help settle it. [Here’s the part I’m trying to figure out](Penn-State-University-Park/Interiors.md#the-hub-and-the-missing-connection).

## Back to campus

My goal is to recreate **Penn State’s University Park campus and the surrounding neighborhoods of State College** in 3D, inside and out, right down to the weird little things that only someone who lived here would remember.

I want you to be able to revisit campus in **all four seasons**. Imagine spring rain on College Avenue, summer mist lifting off Old Main Lawn, autumn leaves swirling down Pattee Mall and that quiet walk home from the library as snow piles up along the sidewalks.

**Want to build your own campus in 3D?** Students, alumni and staff from any university are welcome to join Campus3D-AI and lead the reconstruction of their own campus. Each university gets its own folder in this repository. [Tell us which campus you’d like to build](https://github.com/jpw5567/Campus3D-AI/issues/new?title=New%20campus%20idea).

[**Explore the campus**](Penn-State-University-Park/README.md) · [**See the original 15 landmarks**](Penn-State-University-Park/PROGRESS.md) · [**Share your photos**](https://github.com/jpw5567/Campus3D-AI/issues/new?template=campus-photo.yml) · [**Explore the Blender models**](Penn-State-University-Park/Blender/README.md)

![Old Main, its steps and the armillary sphere seen from the lawn in the 3D model](Penn-State-University-Park/Library/images/view9.jpg)

*Old Main in the model. Campus maps, laser scans and architectural drawings help establish the scale, slopes and layout. Photos fill in the details.*

What surprised me most was how much **GPT** could reconstruct from a handful of photos taken from different angles. With GPT and Codex, I went from trying to get the shape of Old Main right to comparing window frames, door handles and the tiny turtles holding up the armillary sphere.

## We need more photos. More videos. More compute!

I’m after the little things you remember years later that never make it into a campus tour.

For instance, I swear I remember a toilet sitting right in the middle of a room somewhere in South Halls. If my memory is right, I’m afraid we’re going to have to model that too.

| Can you help? | What would make a difference |
| --- | --- |
| [**Outside**](https://github.com/jpw5567/Campus3D-AI/issues/new?template=campus-photo.yml) | Walk around the building. Show us the back door, the weird staircase, the path you cut across in winter. A few overlapping photos are gold. |
| [**Inside**](https://github.com/jpw5567/Campus3D-AI/issues/new?template=campus-photo.yml) | Where photography is allowed, show us what you see when you walk in. Turn around and look back at the entrance. That second angle can connect a whole lobby to the street. |
| [**Campus videos and vlogs**](https://github.com/jpw5567/Campus3D-AI/issues/new?title=Campus%20video%20reference) | Send a public link and a timestamp. A continuous walk from the sidewalk through a doorway and up a flight of stairs can answer ten questions at once. |
| [**More computing power**](https://github.com/jpw5567/Campus3D-AI/issues/new?title=I%20can%20help%20with%20rendering%20or%20testing) | Have a GPU and some time? Help render a building from several angles, test shadows or see how much campus your machine can handle. Tell us what you’d like to try. |

**Please read the [photo guide](CONTRIBUTING.md) before uploading.** Original files with all their camera metadata are especially useful. Attachments are public and may reveal exact locations, times and device details. Only share material you have permission to post. Keep people, private spaces and sensitive information out of the frame.

## How much can I explore today?

The map has **15 individually modeled landmark studies**, counting Pattee and Paterno as one connected complex. Old Botany has a walkable hall based on a 1952 plan. A few other buildings have sample interiors. Most of the work so far is outside, and the surrounding blocks still use simpler shapes.

| Pattee Library | Schwab Auditorium |
| --- | --- |
| ![The library steps and stone reliefs seen from the Mall](Penn-State-University-Park/Library/images/view111.jpg) | ![Schwab’s three arched openings and front steps](Penn-State-University-Park/Library/images/view0.jpg) |
| **Old Botany** | **Biobehavioral Health** |
| ![The red brick and stone entrance at Old Botany](Penn-State-University-Park/Library/images/view30.jpg) | ![The glass terrace and change of grade beside Biobehavioral Health](Penn-State-University-Park/Library/images/view125.jpg) |

[**See what’s built and what’s missing at each landmark**](Penn-State-University-Park/PROGRESS.md) · [**Tell me what I got wrong**](https://github.com/jpw5567/Campus3D-AI/issues/new?template=map-correction.yml)

## Build a piece of Penn State

Each landmark has its own editable [Blender file](Penn-State-University-Park/Blender/README.md). You can start with [Old Main](Penn-State-University-Park/Blender/Buildings/Old-Main.blend) or pick a building you know better than I do. The [build guide](Penn-State-University-Park/BUILD.md) covers the code behind the walk and how to test your changes.

**A small confession** — I know absolutely nothing about Git. I’m figuring out GitHub and pretty much everything else as I go. If you need me to do anything on my end, please just let me know! If you can walk me through it step by step, I’d really appreciate it.

[Campus guide](Penn-State-University-Park/README.md) · [Data sources and credits](Penn-State-University-Park/Notes.md) · [Releases](https://github.com/jpw5567/Campus3D-AI/releases)

*An independent alumni project. Penn State has not endorsed this reconstruction. It is a work in progress and is unsuitable for navigation or accessibility planning.*

---

## One last thing…

My goal is to make a Mario Kart–style game set on campus.
