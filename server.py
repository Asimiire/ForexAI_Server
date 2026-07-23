from flask import Flask, jsonify
import random

app = Flask(__name__)


@app.route("/signal")
def signal():

    pairs = [
        "EUR/USD",
        "GBP/USD",
        "USD/JPY",
        "XAU/USD"
    ]

    actions = [
        "BUY",
        "SELL"
    ]

    result = {
        "pair": random.choice(pairs),
        "action": random.choice(actions),
        "confidence": random.randint(70,90),
        "timeframe": "5 Minutes",
        "reason": "EMA and RSI analysis"
    }

    return jsonify(result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)