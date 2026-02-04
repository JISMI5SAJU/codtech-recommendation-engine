from flask import Flask, request, jsonify
from model import recommend

app = Flask(__name__)

@app.route("/")
def home():
    return "AI Recommendation Engine API Running"

@app.route("/recommend", methods=["GET"])
def get_recommendations():
    movie = request.args.get("movie")

    if not movie:
        return jsonify({"error": "Please provide movie name"}), 400

    results = recommend(movie)

    return jsonify({
        "movie": movie,
        "recommendations": results
    })

if __name__ == "__main__":
    app.run(debug=True)
