import joblib
from utils.preprocess import preprocess_input

# Load model
model = joblib.load("anemia_model.pkl")


def predict_anemia(data):

    # preprocess input
    processed_data = preprocess_input(data)

    # prediction
    prediction = model.predict(processed_data)

    if prediction[0] == 1:

        return {
            "prediction": "⚠️ Anemia Detected",
            "status": 1,
            "advice": "Increase iron intake and consult doctor."
        }

    return {
        "prediction": "✅ Normal",
        "status": 0,
        "advice": "Blood parameters are healthy."
    }