# How the motion camera works

The pictures here come from running the Python version on a drawn scene. The motion and trail pictures are brightened so they are easier to see.

## The idea

A digital picture is a grid of numbers, one brightness per pixel: 0 is black and 255 is the brightest. The camera takes about 30 pictures a second. Subtract the last picture from the current one, and:

- where nothing changed, the answer is 0, which is black
- where something moved, the answer is not 0, so it glows

| Now | What moved |
| --- | --- |
| ![Sunset scene](images/scene-now.png) | ![Only the birds and flowers](images/motion.png) |

## What happens to every frame

1. **Read:** copy the camera picture and work out the brightness of each pixel.
2. **Process:** run the chosen mode to make a new picture.
3. **Add trails:** in Motion and Speed, blend in the fading past.
4. **Show:** draw the result, then wait for the next camera frame.

In [index.html](../index.html), `drawFrame()` runs these steps.

## The modes

### Motion: `onlyMotion()`

For each pixel, take the difference between now and one frame ago, ignoring the sign. Changes smaller than `MIN_CHANGE` become 0, because a camera's readings flicker slightly even when nothing moves.

Large, plain objects may glow only at their edges. Their middle has the same brightness before and after they move, so the subtraction sees no change there.

### Still: `onlyStill()`

Each pixel keeps a running average:

```
average = average + MEMORY × (now − average)
```

Things that stay put settle into the average. Things that pass through barely affect it, so they fade away. In electronics, this is a low-pass filter.

![The scene with the birds gone](images/still.png)

### Speed: `colourBySpeed()`

Subtraction shows that something moved, but not how fast. This mode cuts the picture into 16-pixel tiles. For each tile that changed, it searches the previous frame for the best match. The distance to that match is the speed, in pixels per frame. This is called block matching.

The Python version uses a different method, optical flow (OpenCV's Farneback function), so its result is smoother.

![Birds and flowers coloured by speed](images/speed.png)

### Trails: `addTrails()`

A second picture holds the ghosts. On every frame it:

1. fades the ghosts a little, so that 5% is left after the **Trail** time
2. shows whichever is brighter for each pixel, the ghost or the new picture
3. saves the result as new ghosts, once per **Gap**

| Gap at 0 | Gap above 0 |
| --- | --- |
| ![Smooth trails](images/trails.png) | ![Separate ghosts](images/ghosts.png) |

## Settings in the code

| Name | Effect |
| --- | --- |
| `MIN_CHANGE` | Raise it if the dark areas look noisy; lower it if faint motion is missing |
| `MEMORY` | Smaller means things must stay still longer to appear in Still mode |
| `MAX_SPEED` | The speed, in pixels per frame, that shows as full red |
| `TILE` | The size of the squares tracked in Speed mode |
| `REACH` | How far Speed mode searches for each square |

## Limits

- The camera itself must stay still. If it moves, everything counts as motion.
- Speed is measured in pixels, so near things look faster than far ones.
- Movement beyond `REACH` in one frame can show the wrong colour.
- Speed mode slows down when the whole scene moves. In a laptop test it took about 54 ms per frame, or roughly 18 frames a second.
