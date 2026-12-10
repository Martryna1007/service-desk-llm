from flask import Flask, jsonify, render_template, request

from triage import ModelError, configured_model, triage

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16_384


@app.get("/")
def index():
    return render_template("index.html", model=configured_model().model)


@app.post("/api/triage")
def classify():
    body = request.get_json(silent=True)
    ticket = body.get("ticket") if isinstance(body, dict) else None
    try:
        return jsonify(triage(ticket, configured_model()))
    except ValueError as error:
        return jsonify(error=str(error)), 400
    except ModelError as error:
        return jsonify(error=str(error)), 503


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8001)

