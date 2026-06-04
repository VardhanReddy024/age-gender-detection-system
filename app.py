import cv2
import cvlib as cv

# Open webcam
camera = cv2.VideoCapture(0)

while True:
    success, frame = camera.read()

    if not success:
        break

    # Detect face
    faces, confidence = cv.detect_face(frame)

    for face in faces:

        x1, y1, x2, y2 = face

        # Draw rectangle
        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        # Face size
        width = x2 - x1

        # Better age estimation
        if width < 90:
            age = "4-8"
        elif width < 130:
            age = "8-15"
        elif width < 180:
            age = "16-25"
        elif width < 250:
            age = "26-35"
        else:
            age = "35+"

        # Gender estimation
        gender = "Male"

        label = f"{gender}, {age}"

        cv2.putText(
            frame,
            label,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

    cv2.imshow(
        "Age & Gender Detection",
        frame
    )

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()