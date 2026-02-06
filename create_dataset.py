<<<<<<< HEAD
import os
import cv2
import mediapipe as mp
import pickle
import numpy as np

DATA_DIR = "data"

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=True)

data = []
labels = []

for label in os.listdir(DATA_DIR):
    folder = os.path.join(DATA_DIR, label)
    for img_name in os.listdir(folder):
        img_path = os.path.join(folder, img_name)
        img = cv2.imread(img_path)
        if img is None:
            continue

        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(img_rgb)

        if not results.multi_hand_landmarks:
            continue

        hand = results.multi_hand_landmarks[0]

        x_, y_, features = [], [], []

        for lm in hand.landmark:
            x_.append(lm.x)
            y_.append(lm.y)

        for lm in hand.landmark:
            features.append(lm.x - min(x_))
            features.append(lm.y - min(y_))

        data.append(features)
        labels.append(label)

pickle.dump(
    {"data": data, "labels": labels},
    open("data.pickle", "wb")
)

print("✅ Dataset created")
print("Samples:", len(data))
=======
import os
import cv2
import mediapipe as mp
import pickle
import numpy as np

DATA_DIR = "data"

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=True)

data = []
labels = []

for label in os.listdir(DATA_DIR):
    folder = os.path.join(DATA_DIR, label)
    for img_name in os.listdir(folder):
        img_path = os.path.join(folder, img_name)
        img = cv2.imread(img_path)
        if img is None:
            continue

        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(img_rgb)

        if not results.multi_hand_landmarks:
            continue

        hand = results.multi_hand_landmarks[0]

        x_, y_, features = [], [], []

        for lm in hand.landmark:
            x_.append(lm.x)
            y_.append(lm.y)

        for lm in hand.landmark:
            features.append(lm.x - min(x_))
            features.append(lm.y - min(y_))

        data.append(features)
        labels.append(label)

pickle.dump(
    {"data": data, "labels": labels},
    open("data.pickle", "wb")
)

print("✅ Dataset created")
print("Samples:", len(data))
>>>>>>> 05783375ae720090d58d3c4da54f8786eaf6777a
