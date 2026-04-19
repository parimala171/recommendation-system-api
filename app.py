from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

model = joblib.load("model.pkl")

@app.route("/")
def home():
    return "🛒 Recommendation API Running"

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.json
    user_id = data["customer_id"]

    if user_id not in model.index:
        return jsonify({"error": "User not found"})

    user_data = model.loc[user_id]
    
    # Top 5 products
    recommendations = user_data.sort_values(ascending=False).head(5).index.tolist()

    return jsonify({"recommended_products": recommendations})

if __name__ == "__main__":
    app.run(port=5003)