<<<<<<< HEAD
import cv2
import mediapipe as mp
import numpy as np
import pickle
import time
import os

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

STABLE_FRAMES = 6

# ---------------- CAMERA ----------------
cap = cv2.VideoCapture(0)

# ---------------- WINDOW ----------------
cv2.namedWindow("Sign Language to Text", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Sign Language to Text", 900, 700)

print("Press ESC to quit")

def draw_button(img, x, y, w, h, text, color):
    cv2.rectangle(img, (x, y), (x+w, y+h), color, -1)
    cv2.putText(img, text, (x+10, y+35),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,0), 2)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    detected_gesture = "-"

    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

        xs, ys = [], []
        features = []

        for lm in hand.landmark:
            xs.append(lm.x)
            ys.append(lm.y)

        for lm in hand.landmark:
            features.append(lm.x - min(xs))
            features.append(lm.y - min(ys))

        pred = model.predict([np.array(features)])
        detected_gesture = pred[0]

        # Stability
        if detected_gesture == last_seen_gesture:
            stable_count += 1
        else:
            last_seen_gesture = detected_gesture
            stable_count = 1

        if stable_count >= STABLE_FRAMES:
            if detected_gesture != last_accepted_gesture:
                if detected_gesture == "SPACE":
                    sentence += " "
                elif detected_gesture == "DELETE":
                    sentence = sentence[:-1]
                else:
                    sentence += detected_gesture

                last_accepted_gesture = detected_gesture
    else:
        last_seen_gesture = None
        last_accepted_gesture = None
        stable_count = 0

    # ---------------- UI PANEL ----------------
    panel = np.ones((250, w, 3), dtype=np.uint8) * 230

    cv2.putText(panel, detected_gesture, (20, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0,0,0), 3)

    cv2.rectangle(panel, (20, 80), (w-20, 160), (180,180,180), 2)
    cv2.putText(panel, sentence[-50:], (30, 135),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,0,0), 2)

    # Buttons
    draw_button(panel, 20, 180, 160, 50, "Clear All", (200,200,120))
    draw_button(panel, 220, 180, 220, 50, "Save to a Text File", (120,200,120))
    draw_button(panel, 480, 180, 160, 50, "Quit", (200,120,120))

    # Combine
    final = np.vstack((frame, panel))
    cv2.imshow("Sign Language to Text", final)

    key = cv2.waitKey(1) & 0xFF

    # Keyboard shortcuts
    if key == 27:  # ESC
        break
    elif key == ord('c'):
        sentence = ""
    elif key == ord('s'):
        with open("output.txt", "w") as f:
            f.write(sentence)
        print("Saved to output.txt")

cap.release()
cv2.destroyAllWindows()
=======
import cv2
import mediapipe as mp
import numpy as np
import pickle
import time
import os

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

STABLE_FRAMES = 6

# ---------------- CAMERA ----------------
cap = cv2.VideoCapture(0)

# ---------------- WINDOW ----------------
cv2.namedWindow("Sign Language to Text", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Sign Language to Text", 900, 700)

print("Press ESC to quit")

def draw_button(img, x, y, w, h, text, color):
    cv2.rectangle(img, (x, y), (x+w, y+h), color, -1)
    cv2.putText(img, text, (x+10, y+35),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,0), 2)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    detected_gesture = "-"

    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

        xs, ys = [], []
        features = []

        for lm in hand.landmark:
            xs.append(lm.x)
            ys.append(lm.y)

        for lm in hand.landmark:
            features.append(lm.x - min(xs))
            features.append(lm.y - min(ys))

        pred = model.predict([np.array(features)])
        detected_gesture = pred[0]

        # Stability
        if detected_gesture == last_seen_gesture:
            stable_count += 1
        else:
            last_seen_gesture = detected_gesture
            stable_count = 1

        if stable_count >= STABLE_FRAMES:
            if detected_gesture != last_accepted_gesture:
                if detected_gesture == "SPACE":
                    sentence += " "
                elif detected_gesture == "DELETE":
                    sentence = sentence[:-1]
                else:
                    sentence += detected_gesture

                last_accepted_gesture = detected_gesture
    else:
        last_seen_gesture = None
        last_accepted_gesture = None
        stable_count = 0

    # ---------------- UI PANEL ----------------
    panel = np.ones((250, w, 3), dtype=np.uint8) * 230

    cv2.putText(panel, detected_gesture, (20, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0,0,0), 3)

    cv2.rectangle(panel, (20, 80), (w-20, 160), (180,180,180), 2)
    cv2.putText(panel, sentence[-50:], (30, 135),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,0,0), 2)

    # Buttons
    draw_button(panel, 20, 180, 160, 50, "Clear All", (200,200,120))
    draw_button(panel, 220, 180, 220, 50, "Save to a Text File", (120,200,120))
    draw_button(panel, 480, 180, 160, 50, "Quit", (200,120,120))

    # Combine
    final = np.vstack((frame, panel))
    cv2.imshow("Sign Language to Text", final)

    key = cv2.waitKey(1) & 0xFF

    # Keyboard shortcuts
    if key == 27:  # ESC
        break
    elif key == ord('c'):
        sentence = ""
    elif key == ord('s'):
        with open("output.txt", "w") as f:
            f.write(sentence)
        print("Saved to output.txt")

cap.release()
cv2.destroyAllWindows()
>>>>>>> 05783375ae720090d58d3c4da54f8786eaf6777a
