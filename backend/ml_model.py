import os
import joblib

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.pkl')

# Very small helper: either use trained model or a simple heuristic

def load_model_if_exists():
    if os.path.exists(MODEL_PATH):
        try:
            model = joblib.load(MODEL_PATH)
            return model
        except Exception:
            return None
    return None


def predict_priority(model, features: dict):
    # features: {'arrival': float, 'burst': float}
    if model is not None:
        X = [[features.get('arrival', 0), features.get('burst', 0)]]
        try:
            pred = model.predict(X)[0]
            return str(pred)
        except Exception:
            pass
    # fallback heuristic
    burst = float(features.get('burst', 0))
    if burst > 10:
        return 'High'
    if burst > 5:
        return 'Medium'
    return 'Low'
