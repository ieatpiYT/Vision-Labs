import cv2

camera = cv2.VideoCapture(0)
mode = "r"

while True:
    success, frame = camera.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)

    if mode == "r":
        frame[:, :, 0] = 0
        frame[:, :, 1] = 0
    elif mode == "g":
        frame[:, :, 0] = 0
        frame[:, :, 2] = 0
    elif mode == "b":
        frame[:, :, 1] = 0
        frame[:, :, 2] = 0

    cv2.putText(
        frame,
        "Keys: [r]ed [g]reen [b]lue [n]ormal [q]uit",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2,
    )

    cv2.imshow("Color Filter Camera", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    elif key in [ord("r"), ord("g"), ord("b"), ord("n")]:
        mode = chr(key)

camera.release()
cv2.destroyAllWindows()
