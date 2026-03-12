import requests
import sys

if len(sys.argv) == 2:
    try:
        value = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")
elif len(sys.argv) < 2:
    sys.exit("Missing command-line argument")
else:
    sys.exit("Too many command-line arguments")
    
# print(value)

try:
    url = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=e6623517e5994e09c98c86eab2d369f78e508a54a32552dd097992d0c27fafe1")
    
    # print(url.json())
    
except requests.RequestException:
    sys.exit("Invalid URL")
    
else:
    # bitcoin price in 2026 -> 1 BTC = $67,794.5000
    bitcoin_price = float(url.json()["data"]["priceUsd"])
    amount = bitcoin_price * value
    print(f"${amount:,.4f}")