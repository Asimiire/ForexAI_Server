from flask import Flask, jsonify, request

from market import get_market_data
from analysis import analyze_market


app = Flask(__name__)


@app.route("/signal")
def signal():

    pair = request.args.get(
        "pair",
        "EUR/USD"
    )


    duration = request.args.get(
        "duration",
        "5M"
    )


    # Convert Pocket Option duration
    # to Twelve Data format

    interval_map = {

        "1M": "1min",

        "3M": "5min",

        "5M": "5min"

    }


    interval = interval_map.get(
        duration,
        "5min"
    )


    # Get live candles

    data = get_market_data(
        pair,
        interval
    )


    if data is None:

        return jsonify({

            "error":
            "Market data unavailable"

        })


    # Analyze candles

    result = analyze_market(
        data
    )


    return jsonify({

        "pair":
        pair,


        "signal":
        result["signal"],


        "duration":
        duration,


        "confidence":
        result["confidence"],


        "analysis":
        result["analysis"]

    })



if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )