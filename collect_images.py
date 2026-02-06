<<<<<<< HEAD
import cv2
import mediapipe as mp
import os
import time

# ---------------- SETTINGS ----------------
DATA_DIR = "data"
IMAGES_PER_CLASS = 100
STABLE_FRAMES = 5

# ---------------- MEDIAPIPE ----------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)
mp_draw = mp.solutions.drawing_utils

# ---------------- CAMERA ----------------
cap = cv2.VideoCapture(0)

print("Press key for label (A–Z)")
print("Press ESC to exit")

current_label = None
image_count = 0
stable_count = 0
last_seen = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    hand_detected = False

    if results.multi_hand_landmarks:
        hand_detected = True
        hand = results.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

    # ---------- STABILITY CHECK ----------
    if hand_detected:
        stable_count += 1
    else:
        stable_count = 0

    # ---------- AUTO SAVE ----------
    if (
        current_label is not None
        and hand_detected
        and stable_count >= STABLE_FRAMES
        and image_count < IMAGES_PER_CLASS
    ):
        folder = os.path.join(DATA_DIR, current_label)
        os.makedirs(folder, exist_ok=True)

        cv2.imwrite(
            os.path.join(folder, f"{image_count}.jpg"),
            frame
        )

        image_count += 1
        stable_count = 0
        time.sleep(0.1)

    # ---------- UI ----------
    cv2.rectangle(frame, (0, 0), (640, 120), (0, 0, 0), -1)

    cv2.putText(
        frame,
        f"Label: {current_label if current_label else '-'}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"Images: {image_count}/{IMAGES_PER_CLASS}",
        (20, 90),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )

    cv2.imshow("Collect Hand Images", frame)

    key = cv2.waitKey(1) & 0xFF

    # ---------- KEY CONTROLS ----------
    if key == 27:  # ESC
        break

    elif key != 255:
        current_label = chr(key).upper()
        image_count = 0
        stable_count = 0
        print(f"Collecting for label: {current_label}")

cap.release()
cv2.destroyAllWindows()
=======
import cv2
import mediapipe as mp
import os
import time

# ---------------- SETTINGS ----------------
DATA_DIR = "data"
IMAGES_PER_CLASS = 100
STABLE_FRAMES = 5

# ---------------- MEDIAPIPE ----------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)
mp_draw = mp.solutions.drawing_utils

# ---------------- CAMERA ----------------
cap = cv2.VideoCapture(0)

print("Press key for label (A–Z)")
print("Press ESC to exit")

current_label = None
image_count = 0
stable_count = 0
last_seen = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    hand_detected = False

    if results.multi_hand_landmarks:
        hand_detected = True
        hand = results.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

    # ---------- STABILITY CHECK ----------
    if hand_detected:
        stable_count += 1
    else:
        stable_count = 0

    # ---------- AUTO SAVE ----------
    if (
        current_label is not None
        and hand_detected
        and stable_count >= STABLE_FRAMES
        and image_count < IMAGES_PER_CLASS
    ):
        folder = os.path.join(DATA_DIR, current_label)
        os.makedirs(folder, exist_ok=True)

        cv2.imwrite(
            os.path.join(folder, f"{image_count}.jpg"),
            frame
        )

        image_count += 1
        stable_count = 0
        time.sleep(0.1)

    # ---------- UI ----------
    cv2.rectangle(frame, (0, 0), (640, 120), (0, 0, 0), -1)

    cv2.putText(
        frame,
        f"Label: {current_label if current_label else '-'}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"Images: {image_count}/{IMAGES_PER_CLASS}",
        (20, 90),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )

    cv2.imshow("Collect Hand Images", frame)

    key = cv2.waitKey(1) & 0xFF

    # ---------- KEY CONTROLS ----------
    if key == 27:  # ESC
        break

    elif key != 255:
        current_label = chr(key).upper()
        image_count = 0
        stable_count = 0
        print(f"Collecting for label: {current_label}")

cap.release()
cv2.destroyAllWindows()
>>>>>>> 05783375ae720090d58d3c4da54f8786eaf6777a
