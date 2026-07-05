from flask import Flask, render_template, request, jsonify
from services.language_service import detect_language, redact_pii, summarize_text

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json(force=True, silent=True) or {}
    text = (data.get("text") or "").strip()

    if not text:
        return jsonify({"error": "text field is required"}), 400
    if len(text) > 5000:
        return jsonify({"error": "text too long (max 5000 characters)"}), 400

    response = {}

    try:
        response["language"] = detect_language(text)
    except Exception as e:
        response["language"] = {"error": str(e)}

    try:
        response["pii"] = redact_pii(text)
    except Exception as e:
        response["pii"] = {"error": str(e)}

    try:
        response["summary"] = summarize_text(text)
    except Exception as e:
        response["summary"] = {"error": str(e)}

    return jsonify(response)


if __name__ == "__main__":
    app.run(debug=True)