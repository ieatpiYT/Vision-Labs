import cv2

# Access the webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Could not access webcam")
    exit()

while True:
    # Capture one frame
    success, frame = camera.read()

    if not success:
        break

    # Convert the frame from BGR to grayscale
    grayscale = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Display both images
    cv2.imshow("Original Camera", frame)
    cv2.imshow("Grayscale Camera", grayscale)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
