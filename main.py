import cv2

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Could not access webcam")
    exit()

while True:
    success, frame = camera.read()

    if not success:
        break

    grayscale = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Original Camera", frame)
    cv2.imshow("Grayscale Camera", grayscale)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
