from flask import Flask, render_template, request, jsonify
from QueryProcessor import process_user_query

import logging
logging.getLogger("QueryProcessor").setLevel(logging.INFO)
logging.basicConfig()
app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/api/query", methods=["POST"])
def query():
    data = request.get_json(silent=True)
    query_text = data.get("query") if isinstance(data, dict) else None
    if not isinstance(query_text, str) or not query_text.strip():
        return jsonify({"error": "No query provided"}), 400
    try:
        response = process_user_query(query_text.strip())
    except Exception:
        return jsonify({"error": "Policy service unavailable"}), 503
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
