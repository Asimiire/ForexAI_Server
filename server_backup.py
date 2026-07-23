from flask import Flask, jsonify, request
import random

app = Flask(__name__)


@app.route("/signal")
def signal():

    pair = request.args.get(
        "pair",
        "EUR/USD"
    )

    timeframe = request.args.get(
        "timeframe",
        "5 Minutes"
    )


    # Temporary AI logic
    # We will replace this with real indicators later

    indicators = [
        "EMA bullish + RSI confirmation",
        "MACD momentum increase",
        "Support level bounce"
    ]


    signal_type = random.choice(
        ["CALL", "PUT"]
    )


    result = {

        "pair": pair,

        "signal": signal_type,

        "duration": timeframe,

        "confidence":
            random.randint(70,90),

        "analysis":
            random.choice(indicators)

    }


    return jsonify(result)



if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )