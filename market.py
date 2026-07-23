import requests
import pandas as pd
import os
from dotenv import load_dotenv


load_dotenv()


API_KEY = os.getenv("TWELVE_DATA_API_KEY")


def get_market_data(symbol, interval):

    url = "https://api.twelvedata.com/time_series"


    params = {
        "symbol": symbol,
        "interval": interval,
        "outputsize": 100,
        "apikey": API_KEY
    }


    response = requests.get(
        url,
        params=params
    )


    data = response.json()

print("TWELVE DATA RESPONSE:")
print(data)


if "values" not in data:
    return None


    df = pd.DataFrame(
        data["values"]
    )


    # Convert newest first to oldest first

    df = df.iloc[::-1]


    # Convert prices to numbers

    columns = [
        "open",
        "high",
        "low",
        "close"
    ]


    for column in columns:

        df[column] = (
            df[column]
            .astype(float)
        )


    return df