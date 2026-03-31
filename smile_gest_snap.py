import cv2
from deepface import DeepFace
import pyautogui
import time

cap = cv2.VideoCapture(0)

last_time = time.time()
show_text = False
text_time = 0

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)

    try:
        result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
        emotion = result[0]['dominant_emotion']

        cv2.putText(frame, f"Emotion: {emotion}", (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        # Take screenshot on smile
        if emotion == "happy" and time.time() - last_time > 3:
            pyautogui.screenshot("smile_capture.png")
            last_time = time.time()

            show_text = True
            text_time = time.time()

    except:
        pass

    # Show "Screenshot Saved" for 2 seconds
    if show_text:
        cv2.putText(frame, "Screenshot Saved ✅", (30, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,255), 3)

        if time.time() - text_time > 2:
            show_text = False

    cv2.imshow("Smile Capture", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()