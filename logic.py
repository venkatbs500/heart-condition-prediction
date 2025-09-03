# heart_prediction.py
import librosa
import numpy as np
from tensorflow.keras.models import load_model

# Load your LSTM model (make sure model.h5 is in the same folder)
lstm_model = load_model("model.h5")

def heart_prediction(file_path, duration=10, sr=22050):
    classes = ["artifact", "murmur", # heart_prediction.py
import librosa
import numpy as np
from tensorflow.keras.models import load_model

# Load your LSTM model (make sure model.h5 is in the same folder)
lstm_model = load_model("model.h5")

def heart_prediction(file_path, duration=10, sr=22050):
    classes = ["artifact", "murmur", "normal"]
    input_length = sr * duration

    # Load and preprocess the audio file
    X, sr = librosa.load(file_path, sr=sr, duration=duration)
    dur = librosa.get_duration(y=X, sr=sr)

    # Pad the audio if it's too short
    if round(dur) < duration:
        X = librosa.util.fix_length(X, size=input_length)

    # Extract MFCCs
    mfccs = np.mean(librosa.feature.mfcc(
        y=X, sr=sr, n_mfcc=52, n_fft=512, hop_length=2048
    ).T, axis=0)

    # Predict
    preds_array = lstm_model.predict(mfccs.reshape(1, 52, 1))
    pred_index = np.argmax(preds_array)
    pred_class = classes[pred_index]
    confidence = np.max(preds_array)

    return pred_class, confidence"normal"]
    input_length = sr * duration

    # Load and preprocess the audio file
    X, sr = librosa.load(file_path, sr=sr, duration=duration)
    dur = librosa.get_duration(y=X, sr=sr)

    # Pad the audio if it's too short
    if round(dur) < duration:
        X = librosa.util.fix_length(X, size=input_length)

    # Extract MFCCs
    mfccs = np.mean(librosa.feature.mfcc(
        y=X, sr=sr, n_mfcc=52, n_fft=512, hop_length=2048
    ).T, axis=0)

    # Predict
    preds_array = lstm_model.predict(mfccs.reshape(1, 52, 1))
    pred_index = np.argmax(preds_array)
    pred_class = classes[pred_index]
    confidence = np.max(preds_array)

    return pred_class, confidence