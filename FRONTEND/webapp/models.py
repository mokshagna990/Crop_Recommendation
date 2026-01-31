# models.py
import os
import numpy as np
import pickle

# Try to locate model files relative to this file first
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def try_load(path_candidates):
    """Return loaded object for the first existing candidate path, else None."""
    for p in path_candidates:
        if os.path.exists(p):
            return pickle.load(open(p, 'rb'))
    return None

# Provide your absolute Windows paths as fallbacks (update as needed)
rf = try_load([
    os.path.join(BASE_DIR, "random_forest_model.pkl"),
    r"C:\Users\User\Music\SMART FRAMING\FRONTEND\random_forest_model.pkl"
])
xgb = try_load([
    os.path.join(BASE_DIR, "XGBoost_model.pkl"),
    os.path.join(BASE_DIR, "XGBoost.pkl"),
    r"C:\Users\User\Music\SMART FRAMING\FRONTEND\XGBoost.pkl"
])
svm = try_load([
    os.path.join(BASE_DIR, "SVM_model.pkl"),
    r"C:\Users\User\Music\SMART FRAMING\FRONTEND\SVM_model.pkl"
])

# load scaler and label encoder if available
scaler = try_load([os.path.join(BASE_DIR, "scaler.pkl"), r"C:\Users\User\Music\SMART FRAMING\FRONTEND\scaler.pkl"])
label_encoder = try_load([os.path.join(BASE_DIR, "label_encoder.pkl"), r"C:\Users\User\Music\SMART FRAMING\FRONTEND\label_encoder.pkl"])

# fallback list if you do not have label_encoder saved (less reliable)
fallback_crop_labels = [
    'rice','maize','chickpea','kidneybeans','pigeonpeas','mothbeans',
    'mungbean','blackgram','lentil','pomegranate','banana','mango',
    'grapes','watermelon','muskmelon','apple','orange','papaya',
    'coconut','cotton','jute','coffee'
]

def predict(lst, algo='rf'):
    """
    lst: list of 7 numeric features [N, P, K, temperature, humidity, ph, rainfall]
    algo: 'rf' | 'svm' | 'xgb'
    Returns: predicted crop name (string)
    """
    # convert to 2D numpy array of floats
    test = np.array(lst, dtype=float).reshape(1, -1)

    # If scaler exists, apply same transform used during training
    if scaler is not None:
        try:
            test = scaler.transform(test)
        except Exception as e:
            # If transform fails, raise a clear error for debugging
            raise ValueError(f"Scaler failed to transform input. Error: {e}")

    # choose model
    if algo == 'rf':
        model = rf
    elif algo == 'svm':
        model = svm
    else:
        model = xgb

    if model is None:
        raise ValueError("Requested model is not loaded. Check model file paths.")

    # predict
    pred = model.predict(test)  # numeric label or string label depending on how model was trained

    # If label_encoder available and pred looks numeric, inverse transform
    try:
        # pred may be e.g. array([3]) or array(['rice'], dtype=object)
        if label_encoder is not None:
            # ensure integer dtype when possible
            if np.issubdtype(pred.dtype, np.integer) or pred.dtype == object and str(pred[0]).isdigit():
                pred_int = pred.astype(int)
                crop_name = label_encoder.inverse_transform(pred_int)[0]
            else:
                # if predict returns encoded ints as floats, cast
                try:
                    pred_int = pred.astype(int)
                    crop_name = label_encoder.inverse_transform(pred_int)[0]
                except Exception:
                    # maybe model already returns string labels
                    crop_name = str(pred[0])
        else:
            # No label encoder: if model returns string, use it; otherwise map via fallback list
            if isinstance(pred[0], str):
                crop_name = pred[0]
            else:
                idx = int(pred[0])
                crop_name = fallback_crop_labels[idx] if idx < len(fallback_crop_labels) else str(pred[0])
    except Exception as e:
        # last-resort fallback
        try:
            crop_name = str(pred[0])
        except:
            raise ValueError(f"Failed to decode prediction. Raw pred: {pred}; Error: {e}")

    return crop_name
