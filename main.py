import numpy as np
import cv2 

cap = cv2.VideoCapture(0)

while True:
    ret, frame  = cap.read()
    width = int(cap.get(3))
    height = int(cap.get(4))

    # Take BGR pixel values and covert to HSV (Hue, saturation, and lightness)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    cv2.imshow('blue line', img)

    if cv2.waitKey(1) == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()