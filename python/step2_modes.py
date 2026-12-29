"""Step 2: three ways of seeing, plus onion-skin trails.

Keys: 1 = only motion, 2 = only still things, 3 = colour by speed, q = quit
Sliders (modes 1 and 3): Trail = how long ghosts last, Gap = time between ghosts
"""
import time

import cv2
import numpy as np

# Numbers to play with
MIN_CHANGE = 15     # mode 1: ignore changes smaller than this (camera noise)
MEMORY = 0.03       # mode 2: smaller = things must stay still longer to appear
MIN_SPEED = 1.0     # mode 3: slower than this (pixels per frame) is black
MAX_SPEED = 15.0    # mode 3: this fast or faster is full red


def only_motion(current, previous):
    motion = cv2.absdiff(current, previous)
    motion[motion < MIN_CHANGE] = 0      # otherwise the trails would collect noise
    return motion


def only_still(frame, average):
    cv2.accumulateWeighted(frame, average, MEMORY)   # average += MEMORY * (frame - average)
    return cv2.convertScaleAbs(average)              # decimals back to 0-255


def colour_by_speed(current, previous):
    # Work on a quarter-size copy, because finding movement is slow
    now = cv2.resize(current, None, fx=0.25, fy=0.25)
    before = cv2.resize(previous, None, fx=0.25, fy=0.25)

    # For every pixel: how far did it move (x, y) since the last frame?
    flow = cv2.calcOpticalFlowFarneback(before, now, None, 0.5, 3, 15, 3, 5, 1.2, 0)
    speed = 4 * np.hypot(flow[..., 0], flow[..., 1])      # Pythagoras; 4 undoes the shrink

    level = np.clip(speed / MAX_SPEED * 255, 0, 255).astype(np.uint8)
    picture = cv2.applyColorMap(level, cv2.COLORMAP_JET)  # blue = slow, red = fast
    picture[speed < MIN_SPEED] = 0
    return cv2.resize(picture, (current.shape[1], current.shape[0]))


camera = cv2.VideoCapture(0)
ok, frame = camera.read()
if not ok:
    raise SystemExit("No picture from the camera. Is another app using it?")
previous = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
average = frame.astype(np.float32)

cv2.namedWindow("Camera")
cv2.createTrackbar("Trail x0.1s", "Camera", 10, 50, lambda value: None)
cv2.createTrackbar("Gap x0.1s", "Camera", 0, 10, lambda value: None)
ghosts = None                          # the fading past; None = nothing yet
last_time = last_stamp = time.monotonic()
mode = "1"
print(__doc__)

while True:
    ok, frame = camera.read()
    if not ok:
        break
    current = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    still = only_still(frame, average)     # runs in every mode, so its memory stays fresh
    if mode == "1":
        picture = only_motion(current, previous)
    elif mode == "2":
        picture = still
    else:
        picture = colour_by_speed(current, previous)
    previous = current

    # Onion skin: fade the old ghosts, then lay the new picture over them
    now = time.monotonic()
    trail = cv2.getTrackbarPos("Trail x0.1s", "Camera") / 10
    gap = cv2.getTrackbarPos("Gap x0.1s", "Camera") / 10
    if mode != "2" and trail > 0:
        if ghosts is None:
            ghosts = picture.astype(np.float32)
        ghosts *= 0.05 ** ((now - last_time) / trail)      # 5% left after `trail` seconds
        shown = np.maximum(ghosts, picture)                # keep whichever is brighter
        if now - last_stamp >= gap:                        # time to leave a new ghost?
            ghosts = shown.astype(np.float32)
            last_stamp = now
        picture = shown.astype(np.uint8)
    last_time = now
    cv2.imshow("Camera", picture)

    key = cv2.waitKey(1)
    if key == ord("q"):
        break
    if key in (ord("1"), ord("2"), ord("3")):
        mode = chr(key)
        ghosts = None                  # start clean in the new mode

camera.release()
cv2.destroyAllWindows()
