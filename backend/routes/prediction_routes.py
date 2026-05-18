from flask import Blueprint, request, jsonify
from services.prediction_service import predict_anemia

prediction_bp = Blueprint("prediction_bp", __name__)


@prediction_bp.route("/predict", methods=["POST"])
def predict():

    try:

        data = request.get_json()

        result = predict_anemia(data)

        return jsonify(result)

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500