"""Step 1: show only what changed between two moments. Press q to quit."""
import cv2

camera = cv2.VideoCapture(0)          # 0 = the first camera on this laptop

ok, frame = camera.read()             # take one photo
if not ok:
    raise SystemExit("No picture from the camera. Is another app using it?")
previous = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)   # keep brightness only

while True:
    ok, frame = camera.read()         # take the next photo
    if not ok:
        break
    current = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    motion = cv2.absdiff(current, previous)   # the whole idea is this line

    cv2.imshow("Only motion", motion)
    previous = current                # "now" becomes "a moment ago"

    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
