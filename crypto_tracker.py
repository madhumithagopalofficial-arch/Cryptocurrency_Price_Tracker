from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

import pandas as pd
import os
import time
from datetime import datetime
from plyer import notification

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

old_prices = {}

while True:

    driver.get("https://coinmarketcap.com")

    time.sleep(10)

    rows = driver.find_elements(By.TAG_NAME, "tr")

    print("\n==============================")
    print("TOP 10 CRYPTO TRACKER")
    print("==============================")

    for row in rows[2:12]:  # Top 10 Coins

        data = row.text.split("\n")

        if len(data) >= 5:

            coin_name = data[1]
            symbol = data[2]
            current_price = data[4]

            print(f"{coin_name} ({symbol}) : {current_price}")

            # First time store price
            if symbol not in old_prices:

                old_prices[symbol] = current_price

            else:

                # Price changed?
                if old_prices[symbol] != current_price:

                    print("\n🔔 PRICE ALERT!")
                    print(f"{coin_name} ({symbol})")
                    print("Old Price :", old_prices[symbol])
                    print("New Price :", current_price)
                    notification.notify(
    title="Crypto Price Alert",
    message=f"{coin_name} ({symbol}) price changed!\nNew Price: {current_price}",
    timeout=5
)

                    current_time = datetime.now().strftime(
                        "%d-%m-%Y %H:%M:%S"
                    )

                    print("Time :", current_time)

                    # CSV History Save
                    history = pd.DataFrame({
                        "Coin": [coin_name],
                        "Symbol": [symbol],
                        "Old Price": [old_prices[symbol]],
                        "New Price": [current_price],
                        "Time": [current_time]
                    })

                    if os.path.exists("price_history.csv"):

                        history.to_csv(
                            "price_history.csv",
                            mode="a",
                            header=False,
                            index=False
                        )

                    else:

                        history.to_csv(
                            "price_history.csv",
                            index=False
                        )

                    # Update latest price
                    old_prices[symbol] = current_price

    print("\nChecking again in 30 seconds...")
    time.sleep(30)