import pandas as pd

def load_dataset():

    data = pd.read_csv("anemia.csv")

    return data


def preprocess_input(data):

    processed_data = pd.DataFrame([{
        "Gender": 1 if data["Gender"] == "Male" else 0,
        "Hemoglobin": float(data["Hemoglobin"]),
        "MCH": float(data["MCH"]),
        "MCHC": float(data["MCHC"]),
        "MCV": float(data["MCV"])
    }])

    return processed_data