import ta


def analyze_market(df):

    confidence = 50

    reasons = []


    # EMA

    ema9 = (
        df["close"]
        .ewm(span=9)
        .mean()
    )


    ema21 = (
        df["close"]
        .ewm(span=21)
        .mean()
    )


    if ema9.iloc[-1] > ema21.iloc[-1]:

        signal = "CALL"

        confidence += 20

        reasons.append(
            "EMA bullish trend"
        )

    else:

        signal = "PUT"

        confidence += 20

        reasons.append(
            "EMA bearish trend"
        )


    # RSI

    rsi = ta.momentum.RSIIndicator(
        df["close"],
        window=14
    ).rsi()


    current_rsi = rsi.iloc[-1]


    if 50 < current_rsi < 70:

        confidence += 15

        reasons.append(
            "RSI confirms buyers"
        )


    elif 30 < current_rsi < 50:

        confidence += 15

        reasons.append(
            "RSI confirms sellers"
        )


    else:

        reasons.append(
            "RSI extreme zone"
        )


    # MACD

    macd = ta.trend.MACD(
        df["close"]
    )


    macd_value = (
        macd.macd_diff()
        .iloc[-1]
    )


    if macd_value > 0:

        confidence += 15

        reasons.append(
            "MACD positive momentum"
        )

    else:

        confidence += 15

        reasons.append(
            "MACD negative momentum"
        )


    if confidence > 95:

        confidence = 95


    return {

        "signal": signal,

        "confidence": confidence,

        "analysis":
            " + ".join(reasons)

    }