<<<<<<< HEAD
import cv2
import mediapipe as mp
import numpy as np
import pickle
import time

# ---------------- LOAD MODEL ----------------
model = pickle.load(open("model.p", "rb"))["model"]

# ---------------- MEDIAPIPE ----------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)
mp_draw = mp.solutions.drawing_utils

# ---------------- STATE ----------------
sentence = ""
last_seen_gesture = None
last_accepted_gesture = None
stable_count = 0

STABLE_FRAMES = 6  # must be same gesture for these many frames

# ---------------- CAMERA ----------------
cap = cv2.VideoCapture(0)

print("Press ESC to exit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    detected_gesture = "-"

    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

        x_, y_, features = [], [], []

        for lm in hand.landmark:
            x_.append(lm.x)
            y_.append(lm.y)

        for lm in hand.landmark:
            features.append(lm.x - min(x_))
            features.append(lm.y - min(y_))

        pred = model.predict([np.array(features)])
        detected_gesture = pred[0]

        # -------- STABILITY CHECK --------
        if detected_gesture == last_seen_gesture:
            stable_count += 1
        else:
            last_seen_gesture = detected_gesture
            stable_count = 1

        # -------- ACCEPT ONLY ONCE --------
        if stable_count >= STABLE_FRAMES:
            if detected_gesture != last_accepted_gesture:

                # Apply rules
                if detected_gesture == "SPACE":
                    sentence += " "
                elif detected_gesture == "DELETE":
                    sentence = sentence[:-1]
                else:
                    sentence += detected_gesture

                last_accepted_gesture = detected_gesture

    else:
        # Hand removed → allow same gesture again
        last_seen_gesture = None
        stable_count = 0
        last_accepted_gesture = None

    # ---------------- UI ----------------
    cv2.rectangle(frame, (0, 0), (640, 110), (0, 0, 0), -1)

    cv2.putText(frame, f"Detected: {detected_gesture}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2)

    cv2.putText(frame, sentence[-40:],
                (20, 90),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 255),
                2)

    cv2.imshow("Hand Sign To Text", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
=======
import cv2
import mediapipe as mp
import numpy as np
import pickle
import time

# ---------------- LOAD MODEL ----------------
model = pickle.load(open("model.p", "rb"))["model"]

# ---------------- MEDIAPIPE ----------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)
mp_draw = mp.solutions.drawing_utils

# ---------------- STATE ----------------
sentence = ""
last_seen_gesture = None
last_accepted_gesture = None
stable_count = 0

STABLE_FRAMES = 6  # must be same gesture for these many frames

# ---------------- CAMERA ----------------
cap = cv2.VideoCapture(0)

print("Press ESC to exit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    detected_gesture = "-"

    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

        x_, y_, features = [], [], []

        for lm in hand.landmark:
            x_.append(lm.x)
            y_.append(lm.y)

        for lm in hand.landmark:
            features.append(lm.x - min(x_))
            features.append(lm.y - min(y_))

        pred = model.predict([np.array(features)])
        detected_gesture = pred[0]

        # -------- STABILITY CHECK --------
        if detected_gesture == last_seen_gesture:
            stable_count += 1
        else:
            last_seen_gesture = detected_gesture
            stable_count = 1

        # -------- ACCEPT ONLY ONCE --------
        if stable_count >= STABLE_FRAMES:
            if detected_gesture != last_accepted_gesture:

                # Apply rules
                if detected_gesture == "SPACE":
                    sentence += " "
                elif detected_gesture == "DELETE":
                    sentence = sentence[:-1]
                else:
                    sentence += detected_gesture

                last_accepted_gesture = detected_gesture

    else:
        # Hand removed → allow same gesture again
        last_seen_gesture = None
        stable_count = 0
        last_accepted_gesture = None

    # ---------------- UI ----------------
    cv2.rectangle(frame, (0, 0), (640, 110), (0, 0, 0), -1)

    cv2.putText(frame, f"Detected: {detected_gesture}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2)

    cv2.putText(frame, sentence[-40:],
                (20, 90),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 255),
                2)

    cv2.imshow("Hand Sign To Text", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
>>>>>>> 05783375ae720090d58d3c4da54f8786eaf6777a
