# HandSigns

HandSigns is a Python computer vision project that recognizes hand gestures from a webcam and turns the predicted gestures into text. It uses MediaPipe Hands to detect hand landmarks and a scikit-learn Random Forest model to classify them.

## Features

- Live webcam input with a mirrored preview
- Hand landmark detection and drawing with MediaPipe
- Gesture classification using a trained model
- Stability filtering to reduce repeated or shaky predictions
- `SPACE` and `DELETE` gesture commands
- Save the generated text to `output.txt` with the `s` key

## Project files

- `collect_images.py` — collects gesture images for a dataset
- `create_dataset.py` — prepares landmark data for training
- `train_classifier.py` — trains and saves the Random Forest model
- `inference_ui.py` — runs the webcam interface and text output
- `inference_live.PY` — live inference script
- `data.pickle` — prepared training data used by the training script
- `model.p` — trained model loaded by the inference scripts

## Requirements

- Python 3
- A working webcam
- OpenCV, MediaPipe, NumPy, and scikit-learn

Install the Python packages with:

```bash
pip install opencv-python mediapipe numpy scikit-learn
```

## Run

From the project folder, start the webcam interface:

```bash
python inference_ui.py
```

The program loads `model.p` from the project folder and opens the default camera. Press `c` to clear the text, `s` to save it to `output.txt`, or `Esc` to quit.

To train the classifier again, make sure `data.pickle` contains the prepared gesture samples, then run:

```bash
python train_classifier.py
```

This writes a new `model.p` file. The recognized gestures depend on the labels and examples used in your training data.
