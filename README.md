# Motion camera

A camera that shows only what moves. Birds and waving hands glow, and anything still fades to black.

![Birds and flowers leaving glowing trails on a black background](docs/images/trails.png)

**[Try it live](https://makisigyangco-spec.github.io/motion-camera/)** and allow the camera when asked.

It is a single web page that runs on a phone or laptop. The page has no code that saves or sends video.

## What it can do

| Mode | What you see |
| --- | --- |
| Motion | Only what moves |
| Still | Only what stays still; moving things fade away |
| Speed | Colour shows speed, from blue (slow) to red (fast) |

In Motion and Speed, **Trail** sets how long movement lingers, and **Gap** turns the smooth trail into separate ghosts, like onion skinning in animation.

## Run it

**On a laptop:** you need Python and a camera. In this folder, run:

```
python -m http.server 8000 --bind 127.0.0.1
```

Then open http://localhost:8000 and allow the camera.

**On a phone:** the page must be on a secure (`https`) address, because phone browsers block the camera otherwise. GitHub Pages works. Rest the phone against something, or your hand's shaking will count as motion.

**The earlier Python versions** are in `python/`. Install OpenCV with `pip install opencv-python`, then run `python python/step1_see_motion.py` or `python python/step2_modes.py`.

## Find your way around

| Path | What it is |
| --- | --- |
| [index.html](index.html) | The app. It stays here because GitHub Pages opens this file first |
| [python/](python/) | The laptop experiments that came first |
| [docs/DOCUMENTATION.md](docs/DOCUMENTATION.md) | How it works |
| [docs/JOURNAL.md](docs/JOURNAL.md) | How it was made and learned, mistakes included |
| [presentation/](presentation/) | Slides for explaining it to anyone |

## How it was made

The first version was built with an AI tutor (Claude), which wrote most of the code while I directed what it should do. I am now relearning it so I can rebuild it by hand. The [journal](docs/JOURNAL.md) follows that.
