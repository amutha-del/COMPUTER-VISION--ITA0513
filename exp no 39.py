import cv2
import time

cap = cv2.VideoCapture("video.mp4")
frames = []

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frames.append(frame)

cap.release()

for frame in reversed(frames):
    cv2.imshow("Reverse Video", frame)
    time.sleep(0.05)
    if cv2.waitKey(1) == 27:
        break

cv2.destroyAllWindows()
