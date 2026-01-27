import cv2
import numpy as np

img = cv2.imread("input.jpg")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

lower = np.array([35, 40, 40])
upper = np.array([85, 255, 255])

mask = cv2.inRange(hsv, lower, upper)
bg_subtracted = cv2.bitwise_and(img, img, mask=mask)

cv2.imshow("Background Subtraction", bg_subtracted)
cv2.waitKey(0)
cv2.destroyAllWindows()
